#!/usr/bin/env bash
set -euo pipefail
if [ $# -lt 1 ]; then
  echo "Usage: new_project.sh <ProjectName>" >&2
  exit 1
fi
ROOT="$(cd "$(dirname "$0")/../.." && pwd)"
NAME="$1"
P="$ROOT/03-Projects/$NAME"
mkdir -p "$P/meetings" "$P/summaries"
cat > "$P/_index.md" <<EOF
---
type: project
status: active
created: $(date +%F)
tags: [type/project, status/active]
---

# $NAME

## Goal

## Scope

## Success Criteria

## Canonical Files
- [[context]]
- [[decisions]]
- [[tasks]]
EOF
cat > "$P/context.md" <<EOF
# Context

## Background

## Constraints
EOF
cat > "$P/decisions.md" <<EOF
# Decisions

## Decision Log
EOF
cat > "$P/tasks.md" <<EOF
# Tasks

## Backlog
- [ ]

## In Progress

## Done
EOF
echo "Created project scaffold: $P"
