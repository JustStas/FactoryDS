# AGENTS.md - Sample Vault Rules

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

## Default no-go zones
- `98-Private-Restricted/`
- `.obsidian/`
- notes marked with frontmatter `agent_access: deny`
- notes marked with frontmatter `sensitivity: private`

## Editing rules
- Prefer append/update over full-note rewrites.
- Preserve frontmatter unless the task is explicitly about metadata cleanup.
- Keep existing headings when possible.
- Use canonical project files instead of random side notes.
- Prefer `[[wikilinks]]` over plain-text references when a stable note exists.
- No bulk move/rename/delete without explicit confirmation.

## Discovery tools
- Prefer explicit vault structure first: project `_index`, `context`, `decisions`, `tasks`, `summaries`, and MOCs.
- Smart Connections is the preferred local-first semantic retrieval layer.
- If semantic search reveals a useful relationship, turn it into an explicit wikilink or MOC link.

## Git discipline
- Keep changes small and reviewable.
- Do not commit secrets, tokens, credentials, or private exports.
- Do not stage contents from `98-Private-Restricted/`.
