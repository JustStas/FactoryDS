---
title: Human-Agent Obsidian Best Practices
created: 2026-02-27
updated: 2026-02-27
type: system
tags: [obsidian, workflow, agent, triage]
---

## Why this exists
A practical operating model for a vault shared by a human and an agent: fast capture, low-friction retrieval, safe edits, and predictable nightly maintenance.

## Research inputs (posts + docs)

### Official Obsidian docs
- Daily notes: https://help.obsidian.md/plugins/daily-notes  
  - Daily notes are intended for journals/logs and are date-linked.
- Properties: https://help.obsidian.md/properties  
  - Structured metadata (YAML/properties) is machine-readable and searchable.
- Templates: https://help.obsidian.md/plugins/templates  
  - Reusable structure + variable insertion improves consistency.

### Obsidian forum
- Workflow showcase: https://forum.obsidian.md/t/my-complete-obsidian-workflow-to-manage-my-life/64522  
  - Highlights PARA/GTD + daily/periodic notes + operational consistency.
- Links vs tags guide: https://forum.obsidian.md/t/a-guide-on-links-vs-tags-in-obsidian/28231  
  - Use links and tags together; links auto-refactor, tags are great for facets/status.
- PARA starter kit: https://forum.obsidian.md/t/para-starter-kit/223  
  - Reinforces actionability-based top-level organization.

### Reddit discussions
- Inbox workflow pain points: https://www.reddit.com/r/ObsidianMD/comments/108mriy/whats_your_inbox_system/  
  - Common pattern: inbox overload when capture outpaces processing.
- Tags vs links practical usage: https://www.reddit.com/r/ObsidianMD/comments/1c9hoom/tags_vs_links/  
  - Pragmatic split: links for concepts/entities, tags for classification/status.

### PARA reference
- Tiago Forte PARA overview: https://fortelabs.com/blog/para/  
  - Organize by actionability (projects/goals), not broad static subjects.

## Adopted standards for this vault

1. **Capture-first, process-later**
   - New/unclassified notes go to `01-Inbox/`.
   - Inbox is a queue, not a permanent home.

2. **Actionability routing (PARA-aligned)**
   - Active execution -> `03-Projects/`
   - Reusable evergreen knowledge -> `04-Knowledge/`
   - Navigation/MOCs -> `05-Maps/`
   - Inactive/completed -> `06-Archive/`

3. **Canonical project files**
   - `context.md`, `decisions.md`, `tasks.md` (+ `meetings/`, `summaries/`).
   - Avoid scattering project truth across random notes.

4. **Structured metadata on important notes**
   - Minimum recommended properties:
     - `title`, `created`, `updated`, `status`, `tags`
   - Add `aliases` for high-value retrieval keys (IDs, client names, dates, variants).

5. **Links-first, tags-second**
   - Use wikilinks (double-bracket note links) for concrete entities/topics that may deserve their own notes.
   - Use tags for facets/status (`#status/*`, `#type/*`, `#priority/*`) and lightweight filtering.

6. **Template-driven consistency**
   - Prefer existing templates in `00-System/Templates/`.
   - Keep note section headers stable where possible (better for deterministic agent edits).

7. **Safe agent edit policy**
   - Append/update targeted sections; avoid rewriting entire notes.
   - Never write in `98-Private-Restricted/` or `.obsidian/`.
   - Prefer explicit notes over implicit assumptions.

8. **Session summaries are standardized**
   - Use `00-System/Templates/Session-Summary-Template.md`.
   - Store in each project under `summaries/`.
   - Include quick reference + decisions + pending tasks.

9. **Weekly memory compaction**
   - Follow `00-System/Docs/Memory-Compaction-SOP.md`.
   - Promote durable signal; archive stale tactical noise.

## Midnight triage SOP (daily)

At **00:00 <TIMEZONE>**:
1. Review `01-Inbox/` notes (especially recently updated or still `status: active/waiting`).
2. For each note, decide one:
   - Keep in Inbox (still active/unresolved),
   - Route to project canonical files,
   - Promote to `04-Knowledge/`,
   - Archive to `06-Archive/` if stale and inactive.
3. Ensure key notes have minimal metadata + aliases for retrieval.
4. Append a short triage summary to `02-Daily/YYYY-MM-DD.md`.
5. Ensure migrated notes include backlinks to project canonical files (`_index`, `context`, `tasks`).
6. Keep edits conservative and reversible.

## Success criteria
- Inbox stays small and actionable.
- High-value notes become easy to find by link, alias, tag, or ID.
- Project truth remains centralized.
- Agent edits are predictable, low-risk, and auditable.
