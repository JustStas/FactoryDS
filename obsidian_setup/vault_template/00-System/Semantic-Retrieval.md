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
