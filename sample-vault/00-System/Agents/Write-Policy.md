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
- Append under the right heading
- Prefer `[[wikilinks]]` over plain-text references when a stable note exists
