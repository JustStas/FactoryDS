---
title: Memory Compaction SOP
created: 2026-03-04
updated: 2026-03-04
type: system
tags: [workflow, maintenance, memory]
---

# Memory Compaction SOP

Run weekly (or after intense work weeks).

## Goal
Keep retrieval fast by preserving signal and archiving noise.

## Inputs
- `02-Daily/*` (last 7 days)
- `03-Projects/*/summaries/*` (recent)
- `03-Projects/*/context.md`
- `03-Projects/*/decisions.md`
- `03-Projects/*/tasks.md`

## Procedure
1. Identify durable facts, accepted decisions, and repeated blockers.
2. Promote durable items into canonical files (`context/decisions/tasks`).
3. Close, reword, or remove stale tasks that no longer matter.
4. Move stale tactical notes to `06-Archive/`.
5. Keep one concise summary entry in each active project for recent state.

## Done criteria
- Active projects can be resumed in <2 minutes.
- No duplicated source-of-truth notes.
- Inbox remains actionable and small.
