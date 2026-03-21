# Git Workflow

This vault is meant to be tracked in Git.

## Goals
- keep a durable rollback trail,
- make agent edits auditable,
- block accidental secret commits,
- keep local-only private material out of Git.

## Never commit
- `98-Private-Restricted/` contents (except the folder README + `.gitignore`)
- `.smart-env/`
- `.obsidian/plugins/`
- `.obsidian/workspace.json`
- secrets, tokens, passwords, private keys, subscription links, private exports

## Local safety
- committed hook path: `.githooks/`
- hook installer: `00-System/Scripts/setup_git_repo.sh`
- secret scan: `00-System/Scripts/git_secret_scan.py`
- nightly snapshot: `00-System/Scripts/nightly_git_snapshot.sh`
