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
