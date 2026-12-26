"""Small offline helper for a dedicated private workspace. POSIX, Python 3.10+."""

import argparse
import fcntl
import json
import os
import re
import stat
import sys
import tempfile
import unicodedata
from datetime import date, datetime, time, timedelta, timezone
from pathlib import Path
from zoneinfo import ZoneInfo, ZoneInfoNotFoundError

ROOT = Path(".")
VAULT = ROOT / "Memory"
INDEX = VAULT / "Index.md"
MARKER = ROOT / ".dot-local-v1"
FOLDERS = [
    VAULT,
    *(VAULT / d for d in ("shared", "topics", "review", "values")),
    ROOT / "runs",
    ROOT / "reports",
]
FIELDS = {
    "id",
    "area",
    "kind",
    "title",
    "aliases",
    "when",
    "text",
    "source",
    "as_of",
    "revision",
    "links",
    "expires",
    "needs_value",
}
ACTIVE = {"decision", "fact", "method"}


class KitError(Exception):
    """Fixed diagnostic safe to display."""


def check(condition, message):
    if not condition:
        raise KitError(message)


def slug(value):
    check(
        isinstance(value, str)
        and re.fullmatch(r"[a-z][a-z0-9-]{0,62}", value)
        and value != "index",
        "Use a short lowercase ID with letters, digits or hyphens.",
    )
    return value


def private(path, directory=False):
    mode = path.lstat()
    correct = stat.S_ISDIR(mode.st_mode) if directory else stat.S_ISREG(mode.st_mode)
    check(
        correct
        and mode.st_uid == os.getuid()
        and not mode.st_mode & 0o077
        and (directory or mode.st_nlink == 1),
        "Unsafe path, ownership or permissions.",
    )
    return path


def write(path, text):
    private(path.parent, True)
    if os.path.lexists(path):
        private(path)
    with tempfile.NamedTemporaryFile(
        mode="w", encoding="utf-8", dir=path.parent, delete=False
    ) as out:
        temp = Path(out.name)
        try:
            out.write(text)
            out.flush()
            os.fsync(out.fileno())
            os.replace(temp, path)
        finally:
            temp.unlink(missing_ok=True)
    check(private(path).read_text(encoding="utf-8") == text, "Read-back failed.")


def outside_git(path):
    check(
        not any(os.path.lexists(folder / ".git") for folder in (path, *path.parents)),
        "Choose a private destination outside Git.",
    )


def init(destination):
    root = Path(destination).expanduser().absolute()
    outside_git(root.resolve())
    if not os.path.lexists(root):
        root.mkdir(mode=0o700)
        for folder in FOLDERS:
            (root / folder).mkdir(mode=0o700)
        write(root / "kit.py", Path(__file__).read_text(encoding="utf-8"))
        write(root / INDEX, index_text({}))
        write(root / MARKER, "dot-local-v1\n")
        return {"created": True}
    private(root, True)
    check((root / MARKER).is_file(), "Destination exists. Refusing to adopt it.")
    check(
        private(root / MARKER).read_bytes() == b"dot-local-v1\n"
        and private(root / "kit.py").read_bytes() == Path(__file__).read_bytes(),
        "Different installation. Review changes manually.",
    )
    return {"created": False, "unchanged": True}


def day(value):
    parsed = date.fromisoformat(value)
    check(parsed.isoformat() == value, "Use YYYY-MM-DD dates.")
    return parsed


def validate(record):
    check(isinstance(record, dict) and record.keys() == FIELDS, "Unexpected record fields.")
    slug(record["id"])
    slug(record["area"])
    check(record["kind"] in ACTIVE | {"candidate", "retired"}, "Unknown kind.")
    check(type(record["revision"]) is int and record["revision"] >= 0, "Invalid revision.")
    check(type(record["needs_value"]) is bool, "Invalid value flag.")
    check(
        isinstance(record["aliases"], list) and isinstance(record["links"], list), "Invalid list."
    )
    for item in [record[k] for k in ("title", "when", "text", "source")] + record["aliases"]:
        check(
            isinstance(item, str)
            and item.strip() == item
            and item
            and len(item.splitlines()) == 1
            and not any(
                fragment in item for fragment in ("[[", "]]", "![", "](", "<img", "<iframe")
            ),
            "Use one nonempty plain line per field. Put note IDs in links.",
        )
    for target in record["links"]:
        check(slug(target) != record["id"], "Self-link.")
    check(len(record["links"]) == len(set(record["links"])), "Duplicate link.")
    day(record["as_of"])
    if record["expires"] is not None:
        check(day(record["expires"]) >= day(record["as_of"]), "Check the expiry and source dates.")


def active(record):
    return (
        record["kind"] in ACTIVE
        and day(record["as_of"]) <= date.today()
        and (record["expires"] is None or day(record["expires"]) > date.today())
    )


def location(record):
    if record["kind"] == "candidate":
        folder = VAULT / "review"
    elif record["area"] == "shared":
        folder = VAULT / "shared"
    else:
        folder = VAULT / "topics" / record["area"]
    return folder / (record["id"] + ".md")


def note(record):
    fields = [
        f"{key}: {json.dumps(value, ensure_ascii=False)}"
        for key, value in sorted(record.items())
        if key != "text"
    ]
    refs = " ".join(f"[[{key}]]" for key in record["links"])
    return "\n".join(["---", *fields, "---", "", record["text"], "", refs]).rstrip() + "\n"


def load():
    topics = VAULT / "topics"
    records = {}
    for folder in [VAULT / "shared", VAULT / "review", *topics.iterdir()]:
        if folder.name.startswith("."):
            continue
        private(folder, True)
        for path in folder.glob("*.md"):
            raw = private(path).read_text(encoding="utf-8")
            head, body = raw.split("\n---\n\n", 1)
            record = {"text": body.splitlines()[0]}
            for line in head.splitlines()[1:]:
                key, value = line.split(": ", 1)
                record[key] = json.loads(value)
            validate(record)
            key = record["id"]
            check(
                key not in records
                and record["revision"] > 0
                and location(record) == path
                and raw == note(record),
                "Duplicate, misplaced or modified note. Check the managed files.",
            )
            records[key] = record
    return records


def index_text(records):
    lines = [
        "# Memory",
        "",
        "Check the kind, current conditions and expiry before use.",
        "Use the private workspace instructions. A link grants no authority.",
        "",
    ]
    lines += [f"- [[{key}]]" for key, r in sorted(records.items()) if r["kind"] in ACTIVE]
    return "\n".join(lines) + "\n"


def save(records, record, retire=False):
    key = slug(record["id"])
    previous = records.get(key)
    record.setdefault("expires", previous["expires"] if previous else None)
    record.setdefault("needs_value", previous["needs_value"] if previous else False)
    validate(record)
    check(
        record["revision"] == (previous["revision"] if previous else 0),
        "Stale revision. Read the current note first.",
    )
    check((record["kind"] == "retired") == retire, "Use retire for withdrawals.")
    if previous:
        check(
            record["area"] == previous["area"] and previous["kind"] != "retired",
            "Cannot move topics or revive a retired ID.",
        )
        check(
            previous["kind"] == "candidate" or record["kind"] != "candidate",
            "A candidate cannot replace a confirmed record.",
        )
    for link in record["links"]:
        if not retire:
            check(
                link in records
                and active(records[link])
                and records[link]["area"] in {"shared", record["area"]},
                "Link must point to an active record in scope.",
            )
    record["revision"] += 1
    target = location(record)
    if not target.parent.exists():
        target.parent.mkdir(mode=0o700)
    write(target, note(record))
    if previous and location(previous) != target:
        location(previous).unlink()
    records[key] = record
    write(INDEX, index_text(records))
    return {"saved": key, "revision": record["revision"], "active": active(record)}


def value_path(key):
    return VAULT / "values" / (slug(key) + ".ref.md")


def value_text(record, value):
    return f"[[{record['id']}]]\nrevision: {record['revision']}\n\n{value}\n"


def plain_value(value):
    return bool(
        value
        and value.strip() == value
        and len(value.splitlines()) == 1
        and value.isprintable()
        and not any(c in value for c in "[]<>")
    )


def has_current_value(record, verify=False):
    path = value_path(record["id"])
    if not os.path.lexists(path):
        return False
    with private(path).open(encoding="utf-8") as source:
        header = f"[[{record['id']}]]\nrevision: {record['revision']}\n\n"
        if source.read(len(header)) != header or path.stat().st_size <= len(header) + 1:
            return False
        if verify:
            body = source.read()
            return body.endswith("\n") and plain_value(body[:-1])
    return True


def forget(records, args):
    record = records[slug(args.id)]
    check(
        record["revision"] == args.revision and record["area"] == slug(args.area),
        "Verify the current revision and area.",
    )
    check(
        not any(args.id in item["links"] for item in records.values()),
        "Remove incoming links from the referring notes first.",
    )
    value = value_path(args.id)
    if os.path.lexists(value):
        private(value).unlink()
    location(record).unlink()
    del records[args.id]
    write(INDEX, index_text(records))
    return {"forgotten": args.id}


def manage_value(record, args):
    check(
        record["needs_value"] and record["revision"] == args.revision,
        "Check the value flag and current revision.",
    )
    path = value_path(args.id)
    if args.command == "put":
        check(not has_current_value(record), "Revise the rule before changing its value.")
        value = sys.stdin.read().removesuffix("\n")
        check(plain_value(value), "Use one plain value.")
        write(path, value_text(record, value))
        return {"stored": args.id, "revision": args.revision}
    check(has_current_value(record, verify=True), "Value unavailable for this revision.")
    raw = private(path).read_text(encoding="utf-8")
    value = raw.splitlines()[-1]
    check(raw == value_text(record, value), "Invalid value file.")
    return {"value": value}


def summary(record, scope):
    key = record["id"]
    related = [k for k, item in scope.items() if k in record["links"] or key in item["links"]]
    result = {
        k: record[k]
        for k in ("id", "title", "revision", "when", "text", "as_of", "expires", "needs_value")
    }
    result["related"] = sorted(related)
    result["value_ready"] = record["needs_value"] and has_current_value(record)
    return result


def words(text):
    return re.findall(r"\w+", unicodedata.normalize("NFKC", text).casefold())


def matches(record, query):
    tokens = words(query)
    for term in [record["title"], *record["aliases"]]:
        phrase = words(term)
        if phrase and (
            f" {' '.join(phrase)} " in f" {' '.join(tokens)} "
            or any(len(word) >= 3 and word in tokens for word in phrase)
        ):
            return True
    return False


def audit(records):
    live = {k: r for k, r in records.items() if active(r)}
    stale = []
    for path in (VAULT / "values").glob("*.md"):
        private(path)
        key = slug(path.name.removesuffix(".ref.md"))
        if (
            key not in live
            or not live[key]["needs_value"]
            or not has_current_value(live[key], verify=True)
        ):
            stale.append(key)
    missing = [
        k for k, r in live.items() if r["needs_value"] and not has_current_value(r, verify=True)
    ]
    broken = [
        k
        for k, r in live.items()
        if any(
            ref not in live or live[ref]["area"] not in {"shared", r["area"]} for ref in r["links"]
        )
    ]
    correct = INDEX.exists() and private(INDEX).read_text(encoding="utf-8") == index_text(records)
    return {
        "ok": correct and not (broken or stale or missing),
        "index_current": correct,
        "active": len(live),
        "review": sum(r["kind"] == "candidate" for r in records.values()),
        "expired": sum(
            r["kind"] in ACTIVE and r["expires"] is not None and day(r["expires"]) <= date.today()
            for r in records.values()
        ),
        "check_links": sorted(broken),
        "missing_values": sorted(missing),
        "stale_values": sorted(stale),
    }


def window(end, clock, zone):
    tz = ZoneInfo(zone)
    finish = day(end)
    when = time.fromisoformat(clock)
    check(when.strftime("%H:%M") == clock, "Use HH:MM.")

    def boundary(d):
        local = datetime.combine(d, when, tzinfo=tz)
        check(
            local.utcoffset() == local.replace(fold=1).utcoffset(),
            "Ambiguous or missing local time. Verify the scheduler's actual boundary.",
        )
        return local

    start, stop = boundary(finish - timedelta(days=7)), boundary(finish)
    return {
        "week": finish.strftime("%G-W%V"),
        "zone": zone,
        "start_inclusive": start.isoformat(),
        "end_exclusive": stop.isoformat(),
        "start_utc": start.astimezone(timezone.utc).isoformat(),
        "end_utc": stop.astimezone(timezone.utc).isoformat(),
    }


def coverage(data):
    check(set(data) == {"open", "updated"}, "Supply open and updated samples.")
    result = {}
    for key in ("open", "updated"):
        pair = data[key]
        check(set(pair) == {"collected", "control"}, "Supply collected and control.")
        rows = [pair["collected"], pair["control"]]
        for ids in rows:
            check(
                ids is None
                or (
                    isinstance(ids, list)
                    and all(isinstance(i, str) and i.strip() == i and i for i in ids)
                ),
                "Invalid IDs.",
            )
        if None in rows:
            result[key] = {"status": "unknown"}
        elif any(len(ids) != len(set(ids)) for ids in rows):
            result[key] = {"status": "duplicates"}
        else:
            observed, control = map(set, rows)
            result[key] = {
                "status": "match" if observed == control else "mismatch",
                "count": len(observed),
                "only_collected": sorted(observed - control),
                "only_control": sorted(control - observed),
            }
    result["sets_match"] = all(item["status"] == "match" for item in result.values())
    return result


def workspace(args):
    command = args.command
    for folder in FOLDERS:
        private(folder, True)
    records = load()
    if command == "audit":
        return audit(records)
    if command in {"save", "retire", "forget"}:
        check(
            private(INDEX).read_text(encoding="utf-8") == index_text(records),
            "Index changed. Check the managed files.",
        )
        if command == "save":
            return save(records, json.load(sys.stdin))
        if command == "forget":
            return forget(records, args)
        previous = records[slug(args.id)]
        check(previous["area"] == slug(args.area), "Check the topic before retiring.")
        record = dict(previous, kind="retired", revision=args.revision, links=[])
        return save(records, record, retire=True)
    area = slug(args.area)
    scope = {
        k: r for k, r in sorted(records.items()) if active(r) and r["area"] in {"shared", area}
    }
    if command == "catalog":
        return [{"id": k, "title": r["title"], "aliases": r["aliases"]} for k, r in scope.items()]
    if command == "route":
        return [summary(r, scope) for r in scope.values() if matches(r, args.intent)]
    record = scope[slug(args.id)]
    if command == "read":
        return summary(record, scope) | {
            k: record[k] for k in ("source", "kind", "aliases", "area", "links")
        }
    return manage_value(record, args)


def run():
    os.umask(0o077)
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    commands.add_parser("init").add_argument("destination")
    weekly = commands.add_parser("window")
    for arg in ("end", "clock", "zone"):
        weekly.add_argument(arg)
    for name in (
        "coverage",
        "audit",
        "save",
        "retire",
        "forget",
        "route",
        "catalog",
        "read",
        "put",
        "get",
    ):
        cmd = commands.add_parser(name)
        if name in {"forget", "retire", "read", "put", "get"}:
            cmd.add_argument("id")
        if name in {"forget", "retire", "put", "get"}:
            cmd.add_argument("revision", type=int)
        if name == "route":
            cmd.add_argument("intent")
        if name in {"route", "catalog", "read", "put", "get", "retire", "forget"}:
            cmd.add_argument("--area", default="shared")
    args = parser.parse_args()
    if args.command == "init":
        return init(args.destination)
    if args.command == "window":
        return window(args.end, args.clock, args.zone)
    if args.command == "coverage":
        return coverage(json.load(sys.stdin))
    outside_git(ROOT.resolve())
    private(ROOT, True)
    with private(MARKER).open("rb") as lock:
        fcntl.flock(lock, fcntl.LOCK_EX)
        check(lock.read() == b"dot-local-v1\n", "Unknown workspace.")
        return workspace(args)


if __name__ == "__main__":
    try:
        result = run()
    except KitError as error:
        sys.exit(str(error))
    except (
        OSError,
        KeyError,
        ValueError,
        TypeError,
        IndexError,
        AttributeError,
        OverflowError,
        RecursionError,
        ZoneInfoNotFoundError,
    ):
        # Never echo source material, file contents or untrusted identifiers on errors.
        sys.exit("Check the private workspace, record format, scope, revision and dates.")
    print(json.dumps(result, ensure_ascii=False))
