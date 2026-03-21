# OpenClaw + Obsidian Vault Companion Guide

This file is meant to ship **alongside** `obsidian_setup/vault_template/`.

That means it should **not** duplicate the vault contents file-by-file.
Instead, it explains:
- how the sample vault is meant to work,
- what still needs to be configured outside the vault,
- how OpenClaw should be connected to it,
- which cron jobs to create,
- which prompts to use.

---

# 1. What ships in this repo

This repo section has two parts:

- `obsidian_setup/vault_template/` — the actual sample Obsidian vault scaffold
- `obsidian_setup/agent_setup.md` — this companion guide

## What is already in `obsidian_setup/vault_template/`

Do **not** re-document these inline unless you are changing them.
They already exist inside the vault:

- root `AGENTS.md`
- `00-System/README.md`
- `00-System/Agent-Handbook.md`
- `00-System/Agents/Write-Policy.md`
- `00-System/Linking-Policy.md`
- `00-System/Git-Workflow.md`
- `00-System/Semantic-Retrieval.md`
- `00-System/Workflows.md`
- templates under `00-System/Templates/`
- helper scripts under `00-System/Scripts/`
- MOCs under `05-Maps/`
- folder scaffold for inbox / daily / projects / knowledge / archive / restricted / attachments

So this guide should focus on the **operating model** and the **non-vault setup**.

---

# 2. How the sample vault works

## Core structure

The vault is organized into these zones:

- `01-Inbox` — raw capture
- `02-Daily` — daily notes / lightweight logs
- `03-Projects` — active project source of truth
- `04-Knowledge` — reusable evergreen knowledge
- `05-Maps` — MOCs / navigation
- `06-Archive` — inactive material
- `98-Private-Restricted` — local-only/private content
- `99-Attachments` — files/assets

## Canonical project model

Each real project should use canonical files:

- `_index.md`
- `context.md`
- `decisions.md`
- `tasks.md`
- optional `meetings/`
- optional `summaries/`

The intended split is:
- `context.md` = durable narrative
- `decisions.md` = accepted decisions
- `tasks.md` = execution state / next actions
- `summaries/` = session or periodic synthesis

## Linking model

The vault is **wikilink-first**.

Use:
- `[[wikilinks]]` for durable relationships between projects, concepts, summaries, and notes
- tags mainly for status/classification, not as the main graph

Important rule:
- if a stable note exists, prefer linking it instead of mentioning it in plain text

## Agent model

Agents are supposed to:
- write to Inbox / Daily / canonical project files by default
- avoid `.obsidian/`
- avoid `98-Private-Restricted/` unless explicitly asked
- prefer append/update over destructive rewrites
- convert useful discovered relationships into explicit links

## Privacy model

The vault supports both folder-level and note-level privacy boundaries.

Folder-level:
- `98-Private-Restricted/` is local-only/private by default

Note-level frontmatter:
- `agent_access: deny`
- `agent_access: local-only`
- `sensitivity: private`

## Semantic retrieval model

The intended semantic layer is **Smart Connections**.

Use it for:
- discovery
- resurfacing related notes
- finding useful nearby context

Do **not** use it as a replacement for:
- canonical project files
- explicit links
- `tasks.md`
- `decisions.md`

## Git model

Git is part of the operating model.

Goals:
- rollback
- auditability
- safer agent edits
- daily snapshots

The vault includes:
- `.githooks/pre-commit`
- `00-System/Scripts/git_secret_scan.py`
- `00-System/Scripts/nightly_git_snapshot.sh`
- `00-System/Scripts/setup_git_repo.sh`

These are meant to block obvious secret commits and support safe nightly snapshots.

---

# 3. How to use the sample vault

## Step 1: copy the scaffold

Copy `obsidian_setup/vault_template/` to the real vault location.

Example:

```bash
cp -R obsidian_setup/vault_template /path/to/ObsidianVault
```

From this point on, treat that copied directory as `<VAULT_PATH>`.

## Step 2: open it in Obsidian

Open the copied vault in Obsidian.

At this stage, the main things to verify are:
- files are visible
- wikilinks resolve normally
- the MOCs are present
- templates are in place

## Step 3: read the in-vault docs, not this file

Once the vault is copied, the primary references should be the vault’s own files:

- `AGENTS.md`
- `00-System/README.md`
- `00-System/Workflows.md`
- `00-System/Linking-Policy.md`
- `00-System/Git-Workflow.md`
- `00-System/Semantic-Retrieval.md`

This file is just the companion setup guide.

---

# 4. Non-vault setup you still need to do

These parts are **not** fully contained in `obsidian_setup/vault_template/` and must be configured for the real environment.

## 4.1 Replace environment-specific values

You will need real values for things like:
- `<VAULT_PATH>`
- `<OPENCLAW_WORKSPACE>`
- `<TIMEZONE>`
- `<EMAIL_ACCOUNT>`
- `<GITHUB_OWNER>`
- `<GITHUB_REPO>`
- optional chat delivery target details

## 4.2 Obsidian plugin setup

### Required community plugins
Install and enable:
- `obsidian-local-rest-api`
- `smart-connections`

### Local REST API
Create a local env file such as:

```bash
~/.openclaw/secrets/obsidian-local-rest.env
```

Contents:

```bash
OBSIDIAN_API_KEY=<KEY>
OBSIDIAN_BASE_URL=https://127.0.0.1:27124
OBSIDIAN_VERIFY_SSL=false
```

This is used by:
- `00-System/Scripts/run_obsidian_mcp.sh`
- `obsidian-mcp-server`

### Smart Connections
Enable it inside Obsidian and let it build local embeddings.

Important:
- keep `.smart-env/` local-only
- do not commit it

## 4.3 Git + GitHub

The copied vault should normally live in a **private** GitHub repo.

Suggested flow:

```bash
cd <VAULT_PATH>
git init -b main
git add .
git commit -m "Initialize vault"
```

Create a private GitHub repo, add `origin`, then:

```bash
bash 00-System/Scripts/setup_git_repo.sh
git push -u origin main
```

Verify:

```bash
git config core.hooksPath
```

Expected:

```text
.githooks
```

## 4.4 OpenClaw workspace bootstrap

Outside the vault, you still need the OpenClaw workspace files.

Under `<OPENCLAW_WORKSPACE>`, create/update:
- `AGENTS.md`
- `SOUL.md`
- `USER.md`
- `TOOLS.md`
- `MEMORY.md`
- `HEARTBEAT.md`

### Important workspace rules
The OpenClaw workspace should instruct the agent to:
- treat the Obsidian vault as a second brain
- read the vault root `AGENTS.md` first
- then read `00-System/README.md`
- respect `98-Private-Restricted/`
- respect `.smart-env/` as local-only
- prefer explicit wikilinks
- avoid bypassing the vault’s git safety scripts

This logic belongs to the OpenClaw workspace, not the vault itself.

---

# 5. Cron jobs to create

Use OpenClaw cron jobs rather than shell crontab hacks.
Prefer:
- `sessionTarget: "isolated"`
- `payload.kind: "agentTurn"`

## 5.1 Midnight inbox triage

### Schedule
- `0 0 * * *`
- timezone: `<TIMEZONE>`

### Name
- `Obsidian midnight inbox triage`

### Purpose
Keep `01-Inbox` small and route notes to their proper long-term homes.

### Prompt shape
The cron prompt should tell the agent to:
- read the vault docs:
  - `00-System/Docs/Human-Agent-Vault-Best-Practices.md`
  - `00-System/Workflows.md`
  - `00-System/Linking-Policy.md`
- review `01-Inbox/`
- migrate notes to projects / knowledge / archive when appropriate
- ensure metadata exists on key notes
- add links/backlinks after migration
- update `05-Maps/Projects-MOC.md` when a project becomes active
- append a short note to today’s daily note under `## Midnight Inbox Triage`
- use wikilinks when mentioning projects in the daily note
- never write to `98-Private-Restricted/` or `.obsidian/`

## 5.2 Nightly git snapshot

### Schedule
- `5 0 * * *`
- timezone: `<TIMEZONE>`

### Name
- `Vault nightly git snapshot`

### Purpose
Create a safe daily git snapshot after the midnight triage.

### Prompt shape
The cron prompt should tell the agent to:
- follow `00-System/Git-Workflow.md`
- run exactly:

```bash
bash <VAULT_PATH>/00-System/Scripts/nightly_git_snapshot.sh
```

Then:
- if output is `NO_CHANGES`, keep the run minimal
- if output is `COMMITTED <hash> ...`, append a short note under `## Git Snapshot (00:05)` in the daily note
- if secret scan or push fails, append a short failure note without leaking secret values

## 5.3 Morning inbox + projects briefing

### Schedule
- `0 8 * * *`
- timezone: `<TIMEZONE>`

### Name
- `Morning Gmail + Projects briefing`

### Purpose
Summarize actionable inbox items and meaningful project changes.

### Prompt shape
The cron prompt should tell the agent to:
- scan unread/actionable email from `<EMAIL_ACCOUNT>`
- archive clearly no-action mail after review when safe
- optionally process safe one-click unsubscribes
- read active projects from `05-Maps/Projects-MOC.md`
- summarize only meaningful updates
- when logging project updates into the daily note, use wikilinks to project `_index` notes
- append a short section under `## 08:00 Inbox + Project Briefing`

## 5.4 Optional: daily research/content scan

Use this only if the user publishes content regularly.

### Example schedule
- `30 11 * * *`

### Purpose
Find strong post ideas and summarize them for a content workflow.

## 5.5 Optional: project/service health report

Use this for a specific operational project or service.

### Example schedule
- `30 23 * * *`

### Purpose
Append a concise health report to the daily note and the project’s summaries.

---

# 6. Delivery / messaging rules for cron jobs

Cron outputs should be:
- short
- scan-friendly
- summary-first
- free of secrets
- formatted for chat rather than logs

Good output style:
- short bold heading
- bullets
- `inline code` for short technical values
- no giant dumps

---

# 7. Minimal prompt references for a fresh OpenClaw agent

If handing this setup to a fresh OpenClaw agent, the agent should understand these rules:

## Vault-side reference order
1. vault root `AGENTS.md`
2. `00-System/README.md`
3. other referenced docs as needed

## Workspace-side reference order
1. workspace `AGENTS.md`
2. `SOUL.md`
3. `USER.md`
4. recent `memory/YYYY-MM-DD.md`
5. `MEMORY.md` in the main session

## Behavior expectations
- use the vault proactively
- prefer explicit links over vague text mentions
- keep changes small and reviewable
- do not touch local-only/private areas unless explicitly asked
- use cron for precise recurring work
- use git safety scripts rather than rolling custom commit flows

---

# 8. Validation checklist

A good setup is done when:
- the sample vault has been copied to the real vault path
- Obsidian opens it normally
- required community plugins are installed
- Local REST API is configured
- Smart Connections is enabled
- `.smart-env/` stays out of Git
- Git is initialized
- the GitHub repo is private
- git hooks are configured
- the OpenClaw workspace points to the vault as a second brain
- the midnight triage cron exists
- the nightly snapshot cron exists
- optional cron jobs exist only if relevant
- no secrets are committed
- local-only/private notes stay outside Git

---

# 9. Practical takeaway

The intended pattern is:

- ship a **generic vault scaffold**
- keep the vault itself self-describing through its own docs
- keep this file focused on **external setup + operating guidance**
- use OpenClaw cron for recurring work
- use git for rollback and auditability
- use semantic retrieval as a helper, not a replacement for structure

If you find yourself copying large chunks of the vault docs into this file again, it has become too bloated.