# Git Workflow

This vault is tracked in Git and backed up to a private GitHub repository.

## Goals
- keep a durable rollback trail,
- make agent edits auditable,
- block accidental secret commits,
- keep local-only private material out of Git.

## Tracked by default
- normal vault markdown content,
- system docs,
- templates,
- maps,
- project notes,
- safe Obsidian config files useful for reproducing the vault.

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

## Bootstrap on a fresh clone
```bash
cd <vault>
bash 00-System/Scripts/setup_git_repo.sh
```

## Manual snapshot
```bash
cd <vault>
bash 00-System/Scripts/nightly_git_snapshot.sh
```

Expected outputs:
- `NO_CHANGES`
- `COMMITTED <hash> vault: nightly snapshot YYYY-MM-DD`
- or an error if the secret scan blocks the commit/push

## Commit style
- small, boring, reviewable commits
- one logical change at a time when working manually
- nightly automation uses `vault: nightly snapshot YYYY-MM-DD`
