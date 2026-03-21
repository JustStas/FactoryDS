#!/usr/bin/env bash
set -euo pipefail
ROOT="$(cd "$(dirname "$0")/../.." && pwd)"
DATE="${1:-$(date +%F)}"
F="$ROOT/02-Daily/$DATE.md"
if [ -f "$F" ]; then
  echo "Already exists: $F"; exit 0
fi
cat > "$F" <<EOF
---
date: $DATE
type: daily
tags: [type/daily]
---

# $DATE

## Priorities
- [ ] 

## Notes

## Captured

## Completed

## Carry Forward
EOF
echo "Created daily note: $F"
