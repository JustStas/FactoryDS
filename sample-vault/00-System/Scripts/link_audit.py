#!/usr/bin/env python3
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
IGNORE = {'.git', '.obsidian', '.smart-env', '98-Private-Restricted'}
WIKILINK = re.compile(r"\[\[([^\]|#]+)(?:#[^\]|]+)?(?:\|[^\]]+)?\]\]")

def notes():
    for path in ROOT.rglob('*.md'):
        if set(path.parts) & IGNORE:
            continue
        yield path

def rel(path: Path) -> str:
    return str(path.relative_to(ROOT))

def main() -> int:
    note_paths = list(notes())
    outbound = {rel(p): set() for p in note_paths}
    inbound = {rel(p): set() for p in note_paths}
    stems = {}
    for p in note_paths:
        r = rel(p)
        stems.setdefault(p.stem, set()).add(r)
        stems.setdefault(r[:-3], set()).add(r)
    for path in note_paths:
        source = rel(path)
        text = path.read_text(errors='ignore')
        for m in WIKILINK.finditer(text):
            outbound[source].add(m.group(1).strip())
    for source, targets in outbound.items():
        for t in targets:
            for hit in stems.get(t, set()):
                inbound[hit].add(source)
    print('== Orphans ==')
    for p in sorted(k for k,v in outbound.items() if not v and not inbound[k]):
        print(p)
    return 0

if __name__ == '__main__':
    raise SystemExit(main())
