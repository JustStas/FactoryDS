#!/usr/bin/env bash
set -euo pipefail

ENV_FILE="${HOME}/.openclaw/secrets/obsidian-local-rest.env"

if [[ ! -f "$ENV_FILE" ]]; then
  echo "Missing $ENV_FILE"
  echo "Create it with OBSIDIAN_API_KEY and OBSIDIAN_BASE_URL (recommended)."
  exit 1
fi

set -a
source "$ENV_FILE"
set +a

: "${OBSIDIAN_API_KEY:?OBSIDIAN_API_KEY is required in $ENV_FILE}"

# obsidian-mcp-server expects OBSIDIAN_BASE_URL.
# Backward compatibility: if only HOST/PORT are present, derive BASE_URL.
if [[ -z "${OBSIDIAN_BASE_URL:-}" ]]; then
  OBSIDIAN_SCHEME="${OBSIDIAN_SCHEME:-https}"
  OBSIDIAN_HOST="${OBSIDIAN_HOST:-127.0.0.1}"
  if [[ -z "${OBSIDIAN_PORT:-}" ]]; then
    if [[ "$OBSIDIAN_SCHEME" == "https" ]]; then
      OBSIDIAN_PORT=27124
    else
      OBSIDIAN_PORT=27123
    fi
  fi
  export OBSIDIAN_BASE_URL="${OBSIDIAN_SCHEME}://${OBSIDIAN_HOST}:${OBSIDIAN_PORT}"
fi

export OBSIDIAN_VERIFY_SSL="${OBSIDIAN_VERIFY_SSL:-false}"

exec obsidian-mcp-server
