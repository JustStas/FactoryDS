#!/usr/bin/env python3
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
IGNORE_PARTS = {'.git', '.obsidian', '.smart-env', '98-Private-Restricted'}
WIKILINK = re.compile(r"\[\[([^\]|#]+)(?:#[^\]|]+)?(?:\|[^\]]+)?\]\]")


def notes():
    for path in ROOT.rglob('*.md'):
        parts = set(path.parts)
        if parts & IGNORE_PARTS:
            continue
        yield path


def rel(path: Path) -> str:
    return str(path.relative_to(ROOT))


def main() -> int:
    note_paths = list(notes())
    outbound = {rel(p): set() for p in note_paths}
    inbound = {rel(p): set() for p in note_paths}
    for path in note_paths:
        text = path.read_text(errors='ignore')
        source = rel(path)
        for m in WIKILINK.finditer(text):
            outbound[source].add(m.group(1).strip())
    # lightweight inbound heuristic by stem/path matching
    stems = {}
    for p in note_paths:
        r = rel(p)
        stems.setdefault(p.stem, set()).add(r)
        stems.setdefault(r[:-3], set()).add(r)
    for source, targets in outbound.items():
        for t in targets:
            for hit in stems.get(t, set()):
                inbound.setdefault(hit, set()).add(source)
    orphans = [p for p in outbound if not outbound[p] and not inbound.get(p)]
    low_inbound = [p for p, refs in inbound.items() if len(refs) == 0]
    print('== Orphans (no inbound/outbound wikilinks) ==')
    for p in sorted(orphans):
        print(p)
    print('\n== No inbound wikilinks ==')
    for p in sorted(low_inbound):
        print(p)
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
