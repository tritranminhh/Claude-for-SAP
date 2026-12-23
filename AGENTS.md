# Agent instructions

## Layout

- `.claude/skills`, `.agents/skills` and `.opencode/skills` are mirrored copies of the same SAP skills. Edit all three together.
- `.mcp.json` (Claude Code), `opencode.json` (OpenCode) and `.codex/config.toml` (Codex) define the same MCP servers. Change all three together.
- `config/` holds templates only. Real `config/.env` and `config/*.properties` are gitignored.

## ABAP via MCP

- To modify SAP objects use `mcp-abap-abap-adt-api`: `searchObject` → `transportInfo` → `lock` → `setObjectSource` → `activate` → `unLock`. Always use a transport request, and ask before creating one.
- That community server cannot create behavior definitions or service bindings. Use `adt-mcp-official` for those (VS Code ADT extension on `localhost:2236`, `ADT_MCP_TOKEN` in the environment).
- `mcp-abap-abap-adt-api-110` is the same server on client 110. `mcp-abap-adt` is legacy read-only.

## Environment

- `scripts/load-env.ps1` loads `config/.env` into the current PowerShell session so `${VAR}` placeholders resolve.
- `scripts/use-sap-env.sh <env>` rewrites the ABAP MCP servers' `.env` files from `config/<env>.properties` plus `config/.env`. It expects the servers under `$MCP_TOOLS_DIR` (default `../tools`). Restart the agent session afterwards.
- `.sh` scripts need Git Bash or WSL on Windows.

## Secrets

- Never commit or print `config/.env`. Keep MCP tokens as env-var placeholders, not literals.
- Quote `CPI_CLIENT_SECRET` with single quotes in `.env`: double quotes let bash expand `$` and truncate the secret.

## Project-layout skills

`use-sap-env`, `cpi-sync` (downloads CPI packages into `src/cpi/`) and `abap-backend-register` (registers a Fiori app's backend chain into `src/abap/shared/fiori-backends/`) assume that layout. Adjust paths for your project.
