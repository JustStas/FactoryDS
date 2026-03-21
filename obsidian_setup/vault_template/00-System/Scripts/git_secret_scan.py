#!/usr/bin/env python3
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]

PATTERNS = [
    ("private key", re.compile(r"-----BEGIN [A-Z ]*PRIVATE KEY-----")),
    ("generic secret assignment", re.compile(r"(?im)\b(password|passwd|api[_-]?key|token|secret)\b\s*[:=]\s*[^\s`'\"]+")),
    ("github token", re.compile(r"gh[pousr]_[A-Za-z0-9_]{20,}")),
    ("openai-style key", re.compile(r"sk-[A-Za-z0-9]{20,}")),
    ("aws access key", re.compile(r"AKIA[0-9A-Z]{16}")),
    ("slack token", re.compile(r"xox[baprs]-[A-Za-z0-9-]{10,}")),
    ("inline basic-auth URL", re.compile(r"https?://[^\s/@:]+:[^\s/@]+@")),
    ("vpn/share URI", re.compile(r"(?im)\b(vless|vmess|trojan|ss|hysteria2?)://")),
]

BLOCKED_PATHS = [
    re.compile(r"(^|/)98-Private-Restricted(/|$)"),
    re.compile(r"(^|/)\.smart-env(/|$)"),
]

TEXT_EXTS = {
    ".md", ".txt", ".json", ".yaml", ".yml", ".env", ".cfg", ".conf", ".ini", ".sh", ".py", ".js", ".ts"
}


def run(*args: str) -> str:
    return subprocess.check_output(args, cwd=ROOT, text=True)


def staged_files() -> list[str]:
    out = subprocess.check_output(
        ["git", "diff", "--cached", "--name-only", "--diff-filter=ACMR", "-z"],
        cwd=ROOT,
    )
    return [p.decode("utf-8", "ignore") for p in out.split(b"\x00") if p]


def staged_text(path: str) -> str | None:
    try:
        data = subprocess.check_output(["git", "show", f":{path}"], cwd=ROOT)
    except subprocess.CalledProcessError:
        return None
    suffix = Path(path).suffix.lower()
    if suffix not in TEXT_EXTS:
        try:
            return data.decode("utf-8")
        except UnicodeDecodeError:
            return None
    try:
        return data.decode("utf-8")
    except UnicodeDecodeError:
        return None


def main() -> int:
    files = staged_files()
    findings: list[tuple[str, str, str]] = []
    for path in files:
        normalized = path.replace("\\", "/")
        for rx in BLOCKED_PATHS:
            if rx.search(normalized):
                findings.append((path, "blocked path", "staged file is inside a blocked local-only path"))
                break
        text = staged_text(path)
        if text is None:
            continue
        for label, rx in PATTERNS:
            m = rx.search(text)
            if m:
                snippet = m.group(0).strip().replace("\n", " ")[:180]
                findings.append((path, label, snippet))
                break
    if findings:
        print("git_secret_scan: blocked staged content detected", file=sys.stderr)
        for path, label, snippet in findings:
            print(f"- {path}: {label}: {snippet}", file=sys.stderr)
        print("Unstage or sanitize the files, then try again.", file=sys.stderr)
        return 1
    print("git_secret_scan: ok")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
