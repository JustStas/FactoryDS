# MCP Setup (Obsidian via Local REST API + API key)

This vault now standardizes on the same model as the guide:
- Obsidian Local REST API plugin (inside Obsidian)
- MCP bridge using `obsidian-mcp-server`
- Auth via `OBSIDIAN_API_KEY`

## 1) Obsidian plugin (one-time, manual in app)
1. Open Obsidian → Settings → Community Plugins.
2. Install + enable **Local REST API**.
3. Open plugin settings and generate/copy API key.

## 2) Save credentials locally
Create file: `~/.openclaw/secrets/obsidian-local-rest.env`

```bash
OBSIDIAN_API_KEY=PASTE_KEY_HERE
OBSIDIAN_BASE_URL=https://127.0.0.1:27124
OBSIDIAN_VERIFY_SSL=false
```

(If you deliberately enable non-encrypted HTTP, use `http://127.0.0.1:27123` instead.)

## 3) MCP runtime
Use script:
`00-System/Scripts/run_obsidian_mcp.sh`

It loads the env file and starts `obsidian-mcp-server`.

## 4) Claude Code MCP config
`~/.claude/settings.json` should include:
- `mcpServers.obsidian.command = "npx"`
- `mcpServers.obsidian.args = ["-y", "obsidian-mcp-server"]`
- env vars `OBSIDIAN_API_KEY`, `OBSIDIAN_BASE_URL`, `OBSIDIAN_VERIFY_SSL`

## Safety profile
- Default: read/search tools.
- Write tools: trusted sessions only.
- Delete: manual approval only.
