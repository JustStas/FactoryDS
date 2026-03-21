#!/usr/bin/env bash
set -euo pipefail

ROOT="$(cd "$(dirname "$0")/../.." && pwd)"
cd "$ROOT"

if ! git rev-parse --is-inside-work-tree >/dev/null 2>&1; then
  echo "ERROR: not a git repo: $ROOT"
  exit 1
fi

BRANCH="$(git branch --show-current)"
if [[ -z "$BRANCH" ]]; then
  echo "ERROR: could not determine current branch"
  exit 1
fi

# Stage safe vault changes; ignored files stay out automatically.
git add -A

# Be extra sure blocked local-only paths are not staged.
git reset -q -- 98-Private-Restricted .smart-env .obsidian/plugins .obsidian/workspace.json .obsidian/workspace-mobile.json || true

if git diff --cached --quiet; then
  echo "NO_CHANGES"
  exit 0
fi

python3 "$ROOT/00-System/Scripts/git_secret_scan.py"

STAMP="$(date +%F)"
MSG="vault: nightly snapshot $STAMP"
git commit -m "$MSG" >/tmp/obsidian-nightly-git-commit.log

git push origin "$BRANCH" >/tmp/obsidian-nightly-git-push.log

HASH="$(git rev-parse --short HEAD)"
echo "COMMITTED $HASH $MSG"
