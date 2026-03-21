# OpenClaw + Obsidian Vault Rebuild Spec

Use this as the handoff document for a fresh OpenClaw agent.

Replace angle-bracket placeholders like `<VAULT_PATH>`, `<OPENCLAW_WORKSPACE>`, `<TIMEZONE>`, `<GITHUB_OWNER>`, and `<EMAIL_ACCOUNT>` with real values during setup.

## Purpose

Recreate a vault that is:
- fast for a human to use,
- safe for agent automation,
- structured around canonical project files,
- integrated with OpenClaw,
- linked with Obsidian wikilinks,
- backed by Git + GitHub,
- enhanced by a local-first semantic layer,
- able to run a few high-value cron automations.

---

# 1. Target vault structure

Create this directory structure:

```text
<VAULT_PATH>/
  README.md
  AGENTS.md
  .gitignore
  .githooks/
    pre-commit
  00-System/
    README.md
    Agent-Handbook.md
    Git-Workflow.md
    Linking-Policy.md
    MCP-Setup.md
    Migration-Plan.md
    Naming-Convention.md
    Onboarding-Quickstart.md
    Semantic-Retrieval.md
    Tag-Taxonomy.md
    Workflows.md
    Agents/
      Write-Policy.md
    Docs/
      Human-Agent-Vault-Best-Practices.md
      Memory-Compaction-SOP.md
    Scripts/
      git_secret_scan.py
      link_audit.py
      new_daily.sh
      new_project.sh
      nightly_git_snapshot.sh
      run_obsidian_mcp.sh
      setup_git_repo.sh
    Templates/
      Daily-Template.md
      Decision-Record-Template.md
      Meeting-Template.md
      Project-Index-Template.md
      Session-Summary-Template.md
      Universal-Note-Template.md
  01-Inbox/
  02-Daily/
  03-Projects/
    .project-canonical-spec.md
    _Templates/
      README.md
    OpenClaw/
      _index.md
      context.md
      decisions.md
      implementation-plan.md
      tasks.md
      summaries/
  04-Knowledge/
    Areas/
    People/
    Concepts/
  05-Maps/
    Daily-MOC.md
    Home-MOC.md
    Knowledge-MOC.md
    Projects-MOC.md
  06-Archive/
    Projects/
    Inbox/
  98-Private-Restricted/
    .gitignore
    README.md
  99-Attachments/
```

Notes:
- `98-Private-Restricted/` exists on purpose and is local-only/private by default.
- `.obsidian/` will exist once the vault is opened in Obsidian.
- `.smart-env/` may appear after semantic indexing is enabled; treat it as local-only and keep it out of Git.

---

# 2. Vault operating model

## Zones
- `01-Inbox` — raw capture
- `02-Daily` — daily notes and lightweight logs
- `03-Projects` — active projects
- `04-Knowledge` — reusable knowledge
- `05-Maps` — navigation / MOCs
- `06-Archive` — inactive or completed material

## Core rules
1. Agents write to canonical project files and Inbox/Daily by default.
2. Decisions go in `decisions.md`.
3. Execution state goes in `tasks.md`.
4. Summaries and synthesis go in `summaries/`.
5. New unclassified notes go to `01-Inbox`.
6. Agents do not write to `98-Private-Restricted/` or `.obsidian/` by default.
7. Agents should append targeted updates instead of rewriting whole files.
8. Use **Obsidian wikilinks** as the primary connective tissue of the vault.
9. Semantic retrieval is a discovery aid, not a source of truth.
10. Git is part of the operating model, not an afterthought.

## Canonical project files
Every real project should have:
- `_index.md`
- `context.md`
- `decisions.md`
- `tasks.md`
- optional `meetings/`
- optional `summaries/`

---

# 3. Root-level vault files

## `<VAULT_PATH>/README.md`

```md
# ObsidianVault

Opinionated vault built for human + agent collaboration.

Start here: [[00-System/README]] and [[05-Maps/Home-MOC]].

## Agent entry point
- [[AGENTS]]
```

## `<VAULT_PATH>/AGENTS.md`

This file is the first thing an agent should read before vault work.

Suggested content:

```md
# AGENTS.md - Vault Rules

Read these first before doing vault work:
- `00-System/README.md`
- `00-System/Agent-Handbook.md`
- `00-System/Agents/Write-Policy.md`

## Default write scope
- `01-Inbox/`
- `02-Daily/`
- `03-Projects/<Project>/context.md`
- `03-Projects/<Project>/decisions.md`
- `03-Projects/<Project>/tasks.md`
- `03-Projects/<Project>/meetings/`
- `03-Projects/<Project>/summaries/`

If no clear project mapping exists, write to `01-Inbox/` and leave enough context for triage.

## Default no-go zones
- `98-Private-Restricted/`
- `.obsidian/`
- notes marked with frontmatter `agent_access: deny`
- notes marked with frontmatter `sensitivity: private`

## Sensitivity conventions
- `agent_access: deny` → do not read, summarize, quote, or modify unless explicitly asked.
- `agent_access: local-only` → only local/trusted/manual agent workflows may access; cloud-backed agents should not.
- `sensitivity: private` → treat as private even if the note sits outside `98-Private-Restricted/`.
- When in doubt, keep sensitive content out of summaries and move or propose moving it to `98-Private-Restricted/`.

## Editing rules
- Prefer append/update over full-note rewrites.
- Preserve frontmatter unless the task is explicitly about metadata cleanup.
- Keep existing headings when possible.
- Use canonical project files instead of creating random side notes.
- Use `[[wikilinks]]` for project/concept/note relationships instead of plain-text references when a stable note exists.
- When updating daily notes, link active projects to their `_index` note.
- No bulk move/rename/delete without explicit confirmation.

## Discovery tools
- Prefer explicit vault structure first: project `_index`, `context`, `decisions`, `tasks`, `summaries`, and MOCs.
- Smart Connections is the local-first semantic retrieval layer for finding related notes that are not already explicitly linked.
- If semantic search reveals a useful relationship, turn it into an explicit wikilink or MOC link.

## Git discipline
- Keep changes small and reviewable.
- Do not commit secrets, tokens, credentials, or private exports.
- Do not stage contents from `98-Private-Restricted/`.
```

## `<VAULT_PATH>/.gitignore`

```gitignore
# macOS
.DS_Store

# Editor/temp noise
*.swp
*.tmp

# Obsidian local UI state
.obsidian/workspace.json
.obsidian/workspace-mobile.json
.obsidian/cache/

# Installed plugin code + plugin-local data
.obsidian/plugins/
.smart-env/
```

## `<VAULT_PATH>/98-Private-Restricted/README.md`

```md
# 98-Private-Restricted

Use this folder for notes that should stay out of normal agent workflows.

Rules:
- Do not let agents read, summarize, quote, or modify files here unless explicitly asked.
- Do not sync folder contents to GitHub by default.
- If a note outside this folder becomes sensitive, move it here or mark it with frontmatter like:
  - `agent_access: deny`
  - `sensitivity: private`

This README is intentionally versioned. The actual private contents are not.
```

## `<VAULT_PATH>/98-Private-Restricted/.gitignore`

```gitignore
*
!.gitignore
!README.md
```

---

# 4. System docs

## `<VAULT_PATH>/00-System/README.md`

```md
# Vault Operating System

This vault is structured for fast human use and safe agent automation.

## Zones
- `01-Inbox` — raw capture
- `02-Daily` — day notes
- `03-Projects` — active project work
- `04-Knowledge` — reusable knowledge
- `05-Maps` — MOCs and navigation
- `06-Archive` — completed/retired

## Core Rules
1. Agents only write to canonical project files and Inbox/Daily by default.
2. Decisions go in `decisions.md`, tasks in `tasks.md`.
3. Summaries and synthesis go in `summaries/`.
4. New unclassified notes go to `01-Inbox`.

## Operating docs
- [[Docs/Human-Agent-Vault-Best-Practices]]
- [[Workflows]]
- [[Linking-Policy]]
- [[Git-Workflow]]
- [[Semantic-Retrieval]]

## Agent docs
- [[Agent-Handbook]]
- [[Agents/Write-Policy]]

## Reference docs
- [[Onboarding-Quickstart]]
- [[Naming-Convention]]
- [[Tag-Taxonomy]]
- [[MCP-Setup]]
- [[Migration-Plan]]
- [[Docs/Memory-Compaction-SOP]]
- [[../03-Projects/.project-canonical-spec|Project Canonical Spec]]

## Templates
- [[Templates/Daily-Template]]
- [[Templates/Decision-Record-Template]]
- [[Templates/Meeting-Template]]
- [[Templates/Project-Index-Template]]
- [[Templates/Session-Summary-Template]]
- [[Templates/Universal-Note-Template]]
```

## `<VAULT_PATH>/00-System/Agent-Handbook.md`

```md
# Agent Handbook (Vault Edition)

## Where to write
- Quick capture: `01-Inbox/`
- Work logs: `02-Daily/`
- Project state: `03-Projects/<Project>/context.md|decisions.md|tasks.md`
- Meeting notes: `03-Projects/<Project>/meetings/`
- Summaries: `03-Projects/<Project>/summaries/`

## Where not to write
- `98-Private-Restricted/`
- `.obsidian/`
- notes marked with frontmatter `agent_access: deny`
- notes marked with frontmatter `sensitivity: private`

## Privacy boundary
- `agent_access: deny` means do not read, summarize, quote, or modify unless explicitly asked.
- `agent_access: local-only` means only local/trusted/manual agent workflows may access the note.
- If a note is sensitive but still in the normal vault, treat it conservatively and suggest moving it to `98-Private-Restricted/`.

## Conflict avoidance
- Prefer append operations under existing headings.
- If structure mismatch, add a clearly named section instead of rewriting.
- Leave TODO markers when uncertain instead of destructive edits.
- Prefer explicit `[[wikilinks]]` when referencing projects, concepts, summaries, or durable notes.

## Linking discipline
- Follow `00-System/Linking-Policy.md`.
- In daily notes, link active projects to their `_index` notes.
- If you discover a useful relationship via search or semantic lookup, convert it into an explicit wikilink or MOC link.

## Proactive logging policy
- Default mode: log meaningful outcomes without being asked.
- Keep notes compact: facts, decisions, next actions, links.
- If no clear project mapping, write to `01-Inbox/` and tag for triage.
- During project work, keep `tasks.md` and `decisions.md` current.
- At end of substantial work, add a short summary in `summaries/` or the daily note.
```

## `<VAULT_PATH>/00-System/Agents/Write-Policy.md`

```md
# Agent Write Policy

## Allowed by default
- Create/append in `01-Inbox/` and `02-Daily/`
- Update project canonical files under `03-Projects/<Project>/`:
  - `_index.md`
  - `context.md`
  - `decisions.md`
  - `tasks.md`
- Create `meetings/*.md` and `summaries/*.md` inside a project

## Restricted
- No delete/rename without explicit user confirmation
- No writes under `98-Private-Restricted/`
- No edits in `.obsidian/`

## Update style
- Keep existing headings
- Append under the right heading, don’t rewrite whole files unless asked
- Include source links/backlinks when adding synthesized content
- Prefer `[[wikilinks]]` over plain-text references when a stable note exists

## Sensitivity conventions
- Treat `98-Private-Restricted/` as local-only/private by default.
- If a note has `agent_access: deny` or `sensitivity: private`, do not read, quote, summarize, or edit it unless explicitly asked.
- If a note has `agent_access: local-only`, only local/trusted/manual agent workflows may access it; cloud-backed agents should not.
- When in doubt, keep sensitive material out of summary outputs and move or propose moving it to `98-Private-Restricted/`.
```

## `<VAULT_PATH>/00-System/Workflows.md`

```md
# Workflows

## Capture → Process loop (strict)
1. Fast capture to `01-Inbox/*`.
2. Every inbox note must have minimal metadata within 24h: `type`, `created/date`, `status`, `tags`.
3. Nightly triage at `00:00 <TIMEZONE>` routes Inbox notes to long-term homes.
4. Inbox notes older than 48h with clear project mapping are migrated to `03-Projects/<Project>/...`.
5. If mapping is unclear, keep in Inbox with `#status/waiting` and add missing context.

## Triage cadence
- Daily midnight run follows `00-System/Docs/Human-Agent-Vault-Best-Practices.md`.
- Goal: keep Inbox as a queue, not storage.

## Project flow
1. Create/maintain project scaffold.
2. Keep durable narrative in `context.md`.
3. Record final decisions in `decisions.md`.
4. Keep execution state in `tasks.md` only (single source of truth).
5. Write session/weekly summaries in `summaries/`.
6. Use wikilinks in daily notes, summaries, and knowledge notes so project references resolve back to canonical files.

## Linking discipline
- Follow `00-System/Linking-Policy.md`.
- When daily notes mention active projects, link the project `_index` note.
- When project notes cite supporting notes, add backlinks where reasonable.
- When evergreen knowledge is promoted from a project, link both directions: knowledge note ↔ source project/summary.

## Session summary standard
- Use `00-System/Templates/Session-Summary-Template.md`.
- Place summaries in `03-Projects/<Project>/summaries/`.
- Include: Quick Reference, Decisions, Learnings, Pending Tasks.

## Memory compaction (weekly)
- SOP: [[Docs/Memory-Compaction-SOP]]
- Promote stable facts/decisions from recent summaries into canonical files.
- Archive stale/no-longer-actionable context to `06-Archive/`.

## Knowledge flow
1. Promote stable learnings from projects into `04-Knowledge`.
2. Link from relevant MOC in `05-Maps`.

## Archive flow
- Move completed projects to `06-Archive/Projects/<name>` periodically.
- Move stale Inbox notes to `06-Archive/Inbox/` during nightly triage.
```

## `<VAULT_PATH>/00-System/Linking-Policy.md`

```md
# Linking Policy

Use **Obsidian wikilinks** as the primary connective tissue of the vault.

## Core rule
- **Links first, tags second.**
- Use `[[wikilinks]]` for notes, projects, concepts, people, summaries, and durable relationships.
- Use tags for status/classification/facets only (`#status/*`, `#type/*`, `#priority/*`).

## Minimum linking expectations

### Daily notes
- When mentioning an active project, link to its `_index` note.
- When referencing a concrete task/decision summary, also link `[[tasks]]`, `[[decisions]]`, or the relevant summary note when useful.

### Project notes
- `_index.md` should link to canonical files.
- `summaries/` should link back to `context`, `decisions`, and `tasks`.
- `context.md` and `decisions.md` should link to supporting notes when they cite them.

### Inbox triage
- Migrated notes should gain backlinks to their destination project (`_index`, `context`, `tasks`).
- Promoted knowledge notes should link back to the source project or summary note.

### Maps of Content
- New active projects should appear in `05-Maps/Projects-MOC.md`.
- New evergreen concepts should be linked from the appropriate MOC.

## Alias guidance
- Add `aliases` for names, variants, shorthand, IDs, and date/topic combinations when they help retrieval.

## Anti-patterns
- plain-text project mentions when a stable note exists,
- tag-only relationships where a link should exist,
- random side notes that duplicate a project’s canonical files,
- long daily logs with no project links.
```

## `<VAULT_PATH>/00-System/Git-Workflow.md`

```md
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
```

## `<VAULT_PATH>/00-System/Semantic-Retrieval.md`

```md
# Semantic Retrieval

## Current choice
This vault uses **Smart Connections** as the preferred local-first semantic layer.

Why:
- local embeddings,
- offline/private by default,
- no API key required for the core related-note experience,
- fits the vault without changing canonical note structure.

## Role in the system
Semantic retrieval is a **discovery aid**, not the source of truth.

Use it to:
- surface related notes that do not already share explicit links,
- rediscover older context while writing,
- help humans/agents find nearby concepts.

Do **not** use it as a replacement for:
- canonical project files,
- explicit wikilinks,
- `tasks.md` as the execution source of truth,
- `decisions.md` as the decision record.

## Local data
Smart Connections may create local index data under `.smart-env/`.
That directory is local-only and should stay out of Git.

## Operational rule
If semantic results are useful, convert them into explicit vault structure:
- add wikilinks,
- update the relevant canonical files,
- add aliases or MOC links where appropriate.
```

---

# 5. Templates

## `<VAULT_PATH>/00-System/Templates/Daily-Template.md`

```md
---
date: {{date}}
type: daily
tags: [type/daily]
---

# {{date}}

## Priorities
- [ ]

## Notes

## Linked Projects
- 

## Captured

## Midnight Inbox Triage

## Completed

## Carry Forward
```

## `<VAULT_PATH>/00-System/Templates/Decision-Record-Template.md`

```md
---
type: decision
title: "{{title}}"
project: ""
decision_id: ""
date: {{date}}
status: accepted
tags: [type/decision, status/accepted]
aliases: []
---

# Decision: {{title}}

## Context

## Decision

## Consequences

## Alternatives Considered

## Implementation Tasks
- [ ] Link follow-up task(s) in [[tasks]]
```

## `<VAULT_PATH>/00-System/Templates/Project-Index-Template.md`

```md
---
type: project
status: active
owner: <HUMAN_NAME>
created: {{date}}
tags: [type/project, status/active]
---

# {{title}}

## Goal

## Scope

## Success Criteria

## Canonical Files
- [[context]]
- [[decisions]]
- [[tasks]]

## Latest Summary

## Links
```

## `<VAULT_PATH>/00-System/Templates/Session-Summary-Template.md`

```md
---
type: summary
title: "{{title}}"
project: ""
date: {{date}}
period: session
tags: [type/summary, period/session]
aliases: []
---

# Session Summary: {{title}}

## Quick Reference
- Topics:
- Outcome:
- Files touched:

## Decisions Made
- 

## Key Learnings
- 

## Pending Tasks
- [ ] 

## Follow-ups
- Next step:
- Owner:
- Target date:

## Links
- [[../context]]
- [[../decisions]]
- [[../tasks]]
```

## `<VAULT_PATH>/00-System/Templates/Universal-Note-Template.md`

```md
---
title:
created: {{date}}
updated: {{date}}
type: note
status: active
tags: []
aliases: []
---

## TL;DR

## Context

## Details

## Decisions

## Next Actions

## Links
- 
```

## Optional meeting template

```md
---
type: meeting
title: "{{title}}"
date: {{date}}
tags: [type/meeting]
---

# Meeting: {{title}}

## Participants

## Agenda

## Notes

## Decisions

## Actions
- [ ]
```

---

# 6. Maps of Content

Create at least these files:

## `<VAULT_PATH>/05-Maps/Home-MOC.md`

```md
---
type: moc
tags: [type/moc]
---

# Home MOC

## Daily
- [[05-Maps/Daily-MOC]]
- [[02-Daily/{{today}}|Today]]

## Active Projects
- [[05-Maps/Projects-MOC]]

## Knowledge Domains
- [[05-Maps/Knowledge-MOC]]

## Inbox
- [[01-Inbox]]
```

## `<VAULT_PATH>/05-Maps/Daily-MOC.md`

Generate an index of daily notes grouped by month, for example:

```md
---
type: moc
tags: [type/moc, daily]
---

# Daily MOC

## 2026-03
- [[02-Daily/2026-03-20|2026-03-20]]
- [[02-Daily/2026-03-21|2026-03-21]]
```

## `<VAULT_PATH>/05-Maps/Projects-MOC.md`

```md
---
type: moc
updated: <DATE>
tags: [type/moc]
---

# Projects MOC

## Active
- [[03-Projects/Vault-Design/_index|Vault Design]]
- [[03-Projects/OpenClaw/_index|OpenClaw]]
- [[03-Projects/<PROJECT_NAME>/_index|<PROJECT_NAME>]]

## On Hold
- _(none)_

## Completed
- _(none)_
```

## `<VAULT_PATH>/05-Maps/Knowledge-MOC.md`

```md
# Knowledge MOC

## Concepts

## People

## Areas
```

---

# 7. Helper scripts

## `<VAULT_PATH>/00-System/Scripts/new_daily.sh`

Create `02-Daily/YYYY-MM-DD.md` from the daily template.

## `<VAULT_PATH>/00-System/Scripts/new_project.sh`

Create a project scaffold with:
- `_index.md`
- `context.md`
- `decisions.md`
- `tasks.md`
- `meetings/`
- `summaries/`

## `<VAULT_PATH>/00-System/Scripts/run_obsidian_mcp.sh`

Load `~/.openclaw/secrets/obsidian-local-rest.env` and run `obsidian-mcp-server`.

## `<VAULT_PATH>/00-System/Scripts/git_secret_scan.py`

Scan staged Git content for obvious secrets before commit.

Suggested checks:
- private keys
- password/token/secret assignments
- GitHub tokens
- OpenAI-style keys
- AWS access keys
- Slack tokens
- inline basic-auth URLs
- VPN/share URIs
- blocked staged paths like `98-Private-Restricted/` or `.smart-env/`

## `<VAULT_PATH>/00-System/Scripts/nightly_git_snapshot.sh`

Suggested behavior:
- `git add -A`
- unstage blocked/local-only paths
- run `git_secret_scan.py`
- if no staged changes, print `NO_CHANGES`
- otherwise commit with `vault: nightly snapshot YYYY-MM-DD`
- push current branch
- print `COMMITTED <hash> ...`

## `<VAULT_PATH>/00-System/Scripts/setup_git_repo.sh`

Suggested behavior:

```bash
#!/usr/bin/env bash
set -euo pipefail
ROOT="$(cd "$(dirname "$0")/../.." && pwd)"
cd "$ROOT"
git config core.hooksPath .githooks
echo "Configured git hooks: core.hooksPath=.githooks"
```

## `<VAULT_PATH>/.githooks/pre-commit`

```bash
#!/usr/bin/env bash
set -euo pipefail
ROOT="$(git rev-parse --show-toplevel)"
python3 "$ROOT/00-System/Scripts/git_secret_scan.py"
```

## `<VAULT_PATH>/00-System/Scripts/link_audit.py`

Optional audit script that reports notes with weak/no wikilink connectivity.

Make scripts executable.

---

# 8. Obsidian setup

## Core plugins to enable
At minimum:
- File Explorer
- Search
- Backlinks
- Properties
- Daily Notes
- Templates
- Command Palette
- Outline
- Bookmarks
- File Recovery
- Bases (optional but useful)

## Community plugins to install
Install and enable:
- `obsidian-local-rest-api`
- `smart-connections`

## Local REST API setup
Inside Obsidian:
1. Open Settings → Community Plugins.
2. Install `Local REST API`.
3. Enable it.
4. Generate an API key.

Create:
`~/.openclaw/secrets/obsidian-local-rest.env`

```bash
OBSIDIAN_API_KEY=<KEY>
OBSIDIAN_BASE_URL=https://127.0.0.1:27124
OBSIDIAN_VERIFY_SSL=false
```

## Smart Connections setup
Inside Obsidian:
1. Install `Smart Connections` from Community Plugins.
2. Enable it.
3. Let it build local embeddings.
4. Keep its local index data out of Git.

## Optional obsidian-cli install
Install `obsidian-cli` if appropriate.

Example on macOS:

```bash
brew install yakitrak/yakitrak/obsidian-cli
```

Recommended usage:
- `obsidian-cli set-default "<VaultFolderName>"`
- `obsidian-cli print-default`
- `obsidian-cli search "query"`
- `obsidian-cli search-content "query"`
- `obsidian-cli create "Folder/New note" --content "..." --open`
- `obsidian-cli move "old/path" "new/path"`

---

# 9. Git + GitHub bootstrap

After creating the vault:

1. Initialize git.
2. Create a **private** GitHub repo named something like `<GITHUB_REPO>` under `<GITHUB_OWNER>`.
3. Add remote `origin`.
4. Commit the initial vault structure.
5. Push `main`.
6. Run:

```bash
bash 00-System/Scripts/setup_git_repo.sh
```

7. Verify:

```bash
git config core.hooksPath
```

Expected output:

```text
.githooks
```

---

# 10. OpenClaw workspace bootstrap files

These are not part of the vault itself, but they are part of the behavior that makes the vault useful.
Create them under `<OPENCLAW_WORKSPACE>`.

## `<OPENCLAW_WORKSPACE>/AGENTS.md`

Use a trimmed instruction set with these rules:
- Read `SOUL.md` and `USER.md` at session start.
- Read today’s and yesterday’s `memory/YYYY-MM-DD.md`.
- In the main session, also read `MEMORY.md`.
- Treat the Obsidian vault as a second brain.
- Read the vault root `AGENTS.md` first, then `00-System/README.md`.
- Respect the vault’s local-only rules for `98-Private-Restricted/` and `.smart-env/`.
- Write decisions to `decisions.md`, tasks to `tasks.md`, summaries to `summaries/`.
- Prefer explicit `[[wikilinks]]` over plain-text project references.
- Prefer safe internal actions; ask before external writes/sends if uncertain.
- Avoid destructive actions without confirmation.
- In groups, be selective and do not overshare private context.
- Use heartbeat for lightweight periodic checks; use cron for precise timing.

## `<OPENCLAW_WORKSPACE>/SOUL.md`

Suggested tone:
- helpful
- thorough
- no-bullshit
- resourceful before asking
- concise by default, detailed when useful
- careful with privacy

## `<OPENCLAW_WORKSPACE>/USER.md`

Use placeholders:

```md
# USER.md

- Name: <HUMAN_NAME>
- What to call them: <HUMAN_NAME>
- Timezone: <TIMEZONE>
- Notes: prefers a helpful, thorough, no-bullshit assistant.
```

## `<OPENCLAW_WORKSPACE>/TOOLS.md`

Keep environment-specific notes here.
Also include defaults like:
- vault path,
- GitHub repo URL,
- Smart Connections installed,
- nightly Git snapshot exists,
- prefer `web_fetch` for direct URLs,
- optionally prefer a DuckDuckGo search skill for general web search,
- optionally prefer a Google Workspace CLI skill for Gmail/Calendar/Drive.

## `<OPENCLAW_WORKSPACE>/MEMORY.md`

Store durable preferences and workflow defaults only.
Do not store secrets.
Keep it short.

## `<OPENCLAW_WORKSPACE>/HEARTBEAT.md`

Keep empty by default or with comments only.
Add periodic checklist items only when there is a clear need.

---

# 11. OpenClaw project inside the vault

Create a project at:
`<VAULT_PATH>/03-Projects/OpenClaw/`

Minimum files:
- `_index.md`
- `context.md`
- `decisions.md`
- `implementation-plan.md`
- `tasks.md`
- `summaries/`

Suggested scope:
- secrets hygiene
- prompt/context reduction
- tool/plugin exposure
- session discipline
- cron/heartbeat sanity
- coding isolation
- Obsidian + Git operating model

---

# 12. Cron jobs to recreate

Use OpenClaw cron jobs, not ad-hoc shell scheduling.
Prefer `sessionTarget: "isolated"` and `payload.kind: "agentTurn"`.

## 12.1 Mandatory cron: midnight inbox triage

### Schedule
- `0 0 * * *`
- timezone: `<TIMEZONE>`

### Name
- `Obsidian midnight inbox triage`

### Purpose
Keep `01-Inbox` small, actionable, and routed into the right long-term locations.

### Payload summary
Prompt the agent to:
1. review `01-Inbox/`
2. route notes to projects / knowledge / archive
3. ensure metadata
4. ensure links/backlinks
5. update `05-Maps/Projects-MOC.md` when new active projects appear
6. append a short summary to the daily note under `## Midnight Inbox Triage`
7. never touch `98-Private-Restricted/` or `.obsidian/`

Also instruct it to use wikilinks when mentioning projects in the daily note.

## 12.2 Mandatory cron: nightly git snapshot

### Schedule
- `5 0 * * *`
- timezone: `<TIMEZONE>`

### Name
- `Vault nightly git snapshot`

### Purpose
Create a safe daily Git/GitHub snapshot after the midnight triage.

### Payload summary
Prompt the agent to:
1. follow `00-System/Git-Workflow.md`
2. run exactly:

```bash
bash <VAULT_PATH>/00-System/Scripts/nightly_git_snapshot.sh
```

3. if the script prints `NO_CHANGES`, keep the run quiet/minimal
4. if it prints `COMMITTED <hash> ...`, append a short section to the daily note under `## Git Snapshot (00:05)` with the hash and message plus a link to `[[00-System/Git-Workflow]]`
5. if secret scan or push fails, append a short failure note to the daily note and report the failure without leaking secret values

## 12.3 Recommended cron: morning inbox + projects briefing

### Schedule
- `0 8 * * *`
- timezone: `<TIMEZONE>`

### Name
- `Morning Gmail + Projects briefing`

### Purpose
Give the human a concise morning brief covering inbox and meaningful project updates.

### Payload summary
Prompt the agent to:
- scan unread/actionable email from `<EMAIL_ACCOUNT>`
- archive no-action mail after review when safe
- optionally process safe one-click unsubscribes
- scan active projects from `Projects-MOC.md`
- summarize real updates only
- when logging project updates into the daily note, use wikilinks to project `_index` notes
- append a short section under `## 08:00 Inbox + Project Briefing`

## 12.4 Optional cron: daily research/content scan

Use only if the user runs a publication or content pipeline.

### Example schedule
- `30 11 * * *`

### Name
- `Daily research/content scan`

### Purpose
Find high-signal updates and produce potential post ideas.

## 12.5 Optional cron: project/service health report

Use only for a specific server, service, or operational project.

### Example schedule
- `30 23 * * *`

### Name
- `Project/service daily health report`

### Purpose
Check a service once a day, append a short report to the daily note, and keep a running summary in the project folder.

---

# 13. Delivery and formatting rules for cron summaries

Use human-readable chat formatting:
- short bold heading,
- bullet points,
- inline code for short technical values,
- concise structure,
- no giant logs,
- no secrets.

Keep outputs summary-first.
The main chat should receive conclusions, not raw diagnostic spam.

---

# 14. Validation checklist

A rebuild is done when:
- the folder structure exists,
- the root `AGENTS.md` exists,
- the operating docs exist,
- the template files exist,
- the helper scripts exist and are executable,
- the vault can be opened in Obsidian,
- Local REST API is configured,
- Smart Connections is installed and enabled,
- `.smart-env/` is ignored,
- Git is initialized,
- the GitHub repo is private,
- Git hooks are configured,
- the OpenClaw workspace files point to the vault as a second brain,
- the midnight inbox triage cron exists,
- the nightly Git snapshot cron exists,
- optional cron jobs are present only where relevant,
- no secrets are committed,
- local-only/private notes stay outside Git.

---

# 15. Implementation philosophy

The system should stay boring and reliable.
That means:
- canonical files over random note sprawl,
- append-only edits over destructive rewrites,
- explicit wikilinks over vague references,
- summaries over transcript dumping,
- local-first semantic discovery over cloud-default magic,
- isolated cron work over bloated main-session context,
- Git rollback over wishful thinking,
- durable notes over chat-only memory.

If forced to choose, prefer clarity and recoverability over cleverness.
