#!/usr/bin/env bash
set -euo pipefail
ENV_FILE="${HOME}/.openclaw/secrets/obsidian-local-rest.env"
if [[ ! -f "$ENV_FILE" ]]; then
  echo "Missing $ENV_FILE"
  exit 1
fi
set -a
source "$ENV_FILE"
set +a
: "${OBSIDIAN_API_KEY:?OBSIDIAN_API_KEY is required in $ENV_FILE}"
if [[ -z "${OBSIDIAN_BASE_URL:-}" ]]; then
  export OBSIDIAN_BASE_URL="https://127.0.0.1:27124"
fi
export OBSIDIAN_VERIFY_SSL="${OBSIDIAN_VERIFY_SSL:-false}"
exec obsidian-mcp-server
