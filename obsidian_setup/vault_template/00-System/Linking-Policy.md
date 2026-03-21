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
