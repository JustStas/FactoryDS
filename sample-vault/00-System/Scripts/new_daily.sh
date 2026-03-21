#!/usr/bin/env bash
set -euo pipefail
ROOT="$(cd "$(dirname "$0")/../.." && pwd)"
DATE="${1:-$(date +%F)}"
FILE="$ROOT/02-Daily/$DATE.md"
if [ -f "$FILE" ]; then
  echo "Already exists: $FILE"
  exit 0
fi
cat > "$FILE" <<EOF
---
date: $DATE
type: daily
tags: [type/daily]
---

# $DATE

## Priorities
- [ ]

## Notes

## Linked Projects
- 

## Captured

## Midnight Inbox Triage

## Completed

## Carry Forward
EOF
echo "Created daily note: $FILE"
