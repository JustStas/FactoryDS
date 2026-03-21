# Workflows

## Capture → Process loop (strict)
1. Fast capture to `01-Inbox/*`.
2. Every inbox note must have minimal metadata within 24h: `type`, `created/date`, `status`, `tags`.
3. **Nightly triage at 00:00 <TIMEZONE>** routes Inbox notes to long-term homes.
4. Inbox notes older than 48h with clear project mapping are migrated to `03-Projects/<Project>/...`.
5. If mapping is unclear, keep in Inbox with `#status/waiting` and add missing context.

## Triage cadence
- Daily midnight run follows: `00-System/Docs/Human-Agent-Vault-Best-Practices.md`.
- Goal: keep Inbox as a queue, not storage (target: <=5 active notes).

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
- Move completed projects to `06-Archive/Projects/<name>` monthly.
- Move stale Inbox notes to `06-Archive/Inbox/` during nightly triage.
