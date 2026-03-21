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
