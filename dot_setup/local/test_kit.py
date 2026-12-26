"""Black-box checks. All writes stay in temporary directories."""

import json
import os
import subprocess
import sys
import tempfile
import unittest
from datetime import datetime, timedelta
from pathlib import Path

SOURCE = Path(__file__).resolve().with_name("kit.py")
DEMO = {
    "id": "paper",
    "area": "shared",
    "kind": "decision",
    "title": "Print proofs",
    "aliases": ["print proof", "sample booklet", "пробный оттиск"],
    "when": "Ordering a physical proof",
    "text": "Choose matte paper for a test.",
    "source": "Synthetic exercise",
    "as_of": "2026-01-01",
    "revision": 0,
    "links": [],
}


class KitTest(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.base = Path(tmp.name)
        self.root = self.base / "Local workspace"
        self.memory = self.root / "Memory"
        self.assertTrue(self.start()["created"])

    def invoke(self, *args, data="", ok=True, source=False):
        if not isinstance(data, str):
            data = json.dumps(data)
        proc = subprocess.run(
            [sys.executable, "-I", str(SOURCE if source else self.root / "kit.py"), *args],
            text=True,
            input=data,
            capture_output=True,
            cwd=self.base if source else self.root,
            timeout=10,
        )
        if ok:
            self.assertEqual(proc.returncode, 0, proc.stderr)
            return json.loads(proc.stdout)
        self.assertNotEqual(proc.returncode, 0)
        self.assertFalse(proc.stdout)
        self.assertNotIn("Traceback", proc.stderr)
        return proc.stderr

    def start(self):
        return self.invoke("init", self.root, source=True)

    def save(self, ok=True, **changes):
        return self.invoke("save", data=DEMO | changes, ok=ok)

    def test_repeat_install_and_private_files(self):
        self.save()
        self.assertFalse(self.start()["created"])
        self.assertEqual(self.invoke("audit")["active"], 1)
        for path in [self.root, *self.root.rglob("*")]:
            self.assertEqual(path.stat().st_mode & 0o777, 0o700 if path.is_dir() else 0o600)
        self.assertFalse((self.root / ".git").exists())

    def test_existing_folder_and_git_are_protected(self):
        old = self.base / "unrelated"
        old.mkdir()
        (old / "keep").touch()
        self.invoke("init", old, source=True, ok=False)
        self.assertEqual(list(old.iterdir()), [old / "keep"])
        (old / ".git").mkdir()
        self.invoke("init", old / "inside", source=True, ok=False)
        self.assertFalse((old / "inside").exists())

    def test_ordinary_lookup_and_correction(self):
        self.save()
        self.assertEqual(self.invoke("route", "Order another sample booklet")[0]["id"], "paper")
        self.assertEqual(self.invoke("route", "ПРОБНЫЙ ОТТИСК")[0]["id"], "paper")
        self.assertEqual(self.invoke("route", "other"), [])
        self.assertEqual(self.invoke("catalog")[0]["id"], "paper")
        self.save(revision=1, text="Use recycled stock.")
        self.save(ok=False, revision=1, text="Stale write.")
        self.assertEqual(self.invoke("read", "paper")["text"], "Use recycled stock.")
        self.assertEqual(self.invoke("audit")["active"], 1)

    def test_topics_links_and_backlinks(self):
        self.save()
        self.save(id="layout", area="print", links=["paper"], title="Layout")
        self.assertEqual(self.invoke("read", "paper")["related"], [])
        self.assertEqual(self.invoke("read", "paper", "--area", "print")["related"], ["layout"])
        self.invoke("read", "layout", "--area", "other", ok=False)
        self.save(id="private-link", links=["layout"], ok=False)
        self.assertEqual(len(self.invoke("catalog", "--area", "other")), 1)
        self.assertEqual(len(self.invoke("catalog", "--area", "print")), 2)
        self.assertIn("[[paper]]", (self.memory / "topics/print/layout.md").read_text())
        self.invoke("retire", "layout", "1", ok=False)
        self.invoke("retire", "layout", "1", "--area", "print")
        self.assertEqual(self.invoke("read", "paper", "--area", "print")["related"], [])

    def test_unverified_candidates(self):
        self.save(kind="candidate")
        self.assertEqual(self.invoke("route", "print"), [])
        self.assertEqual(self.invoke("audit")["review"], 1)
        self.assertNotIn("paper", (self.memory / "Index.md").read_text())
        self.save(revision=1, kind="method")
        self.assertFalse((self.memory / "review/paper.md").exists())
        self.assertEqual(self.invoke("read", "paper")["kind"], "method")

    def test_value_is_separate_and_revision_bound(self):
        value = "SYNTHETIC-REFERENCE"
        self.save(needs_value=True)
        self.assertEqual(self.invoke("audit")["missing_values"], ["paper"])
        receipt = self.invoke("put", "paper", "1", data=value)
        self.assertNotIn(value, str(receipt))
        self.invoke("put", "paper", "1", data="different", ok=False)
        for command in [("route", "print"), ("catalog",), ("read", "paper"), ("audit",)]:
            self.assertNotIn(value, str(self.invoke(*command)))
        self.assertEqual(self.invoke("get", "paper", "1")["value"], value)
        self.save(revision=1, text="A different condition.")
        for rev in ("1", "2"):
            self.invoke("get", "paper", rev, ok=False)
        self.assertEqual(self.invoke("audit")["stale_values"], ["paper"])
        self.invoke("put", "paper", "2", data="RECHECKED")
        self.assertTrue(self.invoke("audit")["ok"])
        self.invoke("retire", "paper", "2")
        self.invoke("get", "paper", "3", ok=False)
        self.assertEqual(self.invoke("catalog"), [])

    def test_forget_requires_matching_revision_and_preserves_neighbors(self):
        self.save(needs_value=True)
        self.invoke("put", "paper", "1", data="FICTIONAL")
        self.save(id="other", links=["paper"])
        self.invoke("forget", "paper", "1", ok=False)
        self.save(id="other", revision=1)
        self.invoke("forget", "paper", "2", ok=False)
        self.invoke("forget", "paper", "1", "--area", "wrong", ok=False)
        self.assertEqual(self.invoke("get", "paper", "1")["value"], "FICTIONAL")
        self.invoke("forget", "paper", "1")
        self.assertFalse((self.memory / "values/paper.ref.md").exists())
        self.assertFalse((self.memory / "shared/paper.md").exists())
        self.assertNotIn("paper", (self.memory / "Index.md").read_text())
        self.assertEqual(self.invoke("read", "other")["revision"], 2)
        self.assertTrue(self.invoke("audit")["ok"])

    def test_truncated_value_is_unavailable(self):
        self.save(needs_value=True)
        self.invoke("put", "paper", "1", data="FICTIONAL")
        path = self.memory / "values/paper.ref.md"
        path.write_text(path.read_text().replace("FICTIONAL", ""))
        self.assertFalse(self.invoke("read", "paper")["value_ready"])
        self.assertFalse(self.invoke("audit")["ok"])
        self.invoke("get", "paper", "1", ok=False)

    def test_expiry_and_retirement(self):
        self.save()
        self.save(id="sibling", title="Neighbor", links=["paper"])
        self.invoke("retire", "paper", "1")
        self.save(revision=2, ok=False)
        self.assertEqual(self.invoke("read", "sibling")["related"], [])
        self.assertEqual(self.invoke("audit")["check_links"], ["sibling"])
        self.save(id="sibling", title="Neighbor", revision=1)
        self.save(id="old", expires="2001-01-01", as_of="2000-01-01", needs_value=True)
        self.invoke("put", "old", "1", data="DEMO", ok=False)
        self.assertEqual(self.invoke("audit")["expired"], 1)
        self.assertEqual([r["id"] for r in self.invoke("catalog")], ["sibling"])

    def test_reject_unsafe_paths_and_input(self):
        for key in ["../escape", "/tmp/path", ".hidden", "index", "two words"]:
            self.save(id=key, ok=False)
        self.save(area="..", ok=False)
        self.save(links=["missing"], ok=False)
        self.save(links=["paper"], ok=False)
        self.save(text="[[untracked]]", ok=False)
        self.save(as_of="broken", ok=False)
        self.save(revision=True, ok=False)
        self.assertNotIn("SENSITIVE", self.invoke("save", data="SENSITIVE", ok=False))
        self.assertEqual(self.invoke("audit")["active"], 0)

    def test_reject_symlinks_and_loose_permissions(self):
        self.save()
        target = self.memory / "shared/paper.md"
        target.chmod(0o644)
        self.invoke("audit", ok=False)
        target.chmod(0o600)
        elsewhere = target.rename(self.base / "external")
        target.symlink_to(elsewhere)
        self.invoke("read", "paper", ok=False)
        self.invoke("save", data=DEMO, ok=False)
        self.assertTrue(elsewhere.is_file())
        target.unlink()
        elsewhere.rename(target)
        self.assertTrue(self.invoke("audit")["ok"])
        other = self.memory / "topics/other"
        other.symlink_to(self.base, target_is_directory=True)
        self.invoke("catalog", ok=False)

    def test_reject_changed_index(self):
        (self.memory / "Index.md").write_text("unexpected edit")
        self.assertFalse(self.invoke("audit")["index_current"])
        self.save(ok=False)

    def test_window_across_clock_changes(self):
        for end, hours in [("2026-03-08", 167), ("2026-11-01", 169)]:
            w = self.invoke("window", end, "19:00", "America/New_York")
            elapsed = datetime.fromisoformat(w["end_utc"]) - datetime.fromisoformat(w["start_utc"])
            self.assertEqual(elapsed, timedelta(hours=hours))
        self.invoke("window", "2026-03-08", "02:30", "America/New_York", ok=False)
        self.invoke("window", "2026-11-01", "01:30", "America/New_York", ok=False)
        self.assertEqual(self.invoke("window", "2027-01-03", "19:00", "UTC")["week"], "2026-W53")

    def test_coverage_matches_ids_and_preserves_unknowns(self):
        baseline = {"collected": [], "control": []}
        for read, control, status in [
            ([], [], "match"),
            (["a", "b"], ["b", "a"], "match"),
            (["a"], ["b"], "mismatch"),
            (["b", "b"], ["b"], "duplicates"),
            ([], None, "unknown"),
            (None, None, "unknown"),
        ]:
            data = {"open": baseline, "updated": {"collected": read, "control": control}}
            check = self.invoke("coverage", data=data)
            self.assertEqual(check["updated"]["status"], status)
            self.assertEqual(check["sets_match"], status == "match")


if __name__ == "__main__":
    os.umask(0o077)
    unittest.main()
