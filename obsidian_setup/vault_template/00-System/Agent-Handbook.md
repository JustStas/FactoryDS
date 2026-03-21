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
- Keep notes compact (facts, decisions, next actions, links).
- If no clear project mapping, write to `01-Inbox/` and tag for triage.
- During project work, keep `tasks.md` and `decisions.md` current.
- At end of substantial work, add a short summary in `summaries/` or daily note.
