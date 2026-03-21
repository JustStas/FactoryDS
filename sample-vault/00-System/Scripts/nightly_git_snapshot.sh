#!/usr/bin/env bash
set -euo pipefail
ROOT="$(cd "$(dirname "$0")/../.." && pwd)"
cd "$ROOT"
git add -A
git reset -q -- 98-Private-Restricted .smart-env .obsidian/plugins .obsidian/workspace.json .obsidian/workspace-mobile.json || true
if git diff --cached --quiet; then
  echo "NO_CHANGES"
  exit 0
fi
python3 "$ROOT/00-System/Scripts/git_secret_scan.py"
STAMP="$(date +%F)"
MSG="vault: nightly snapshot $STAMP"
git commit -m "$MSG" >/dev/null
git push origin "$(git branch --show-current)" >/dev/null
HASH="$(git rev-parse --short HEAD)"
echo "COMMITTED $HASH $MSG"
