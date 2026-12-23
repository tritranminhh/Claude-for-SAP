# Claude for SAP

A drop-in AI agent toolkit for SAP development: 60+ skills, MCP server configs and helper scripts for Claude Code, Codex and OpenCode.

## What's inside

| Path | What it is |
|---|---|
| `.claude/skills/` | SAP skills for Claude Code (ABAP, CDS, RAP, BTP, CAP, Fiori/UI5, SAC, HANA, Workflow, WCM, DMS, CPI, draw.io diagrams, …) |
| `.agents/skills/`, `.opencode/skills/` | Mirrored copies of the same skills for other agent CLIs |
| `skills-lock.json` | Pinned upstream skill sources (some from `secondsky/sap-skills`) |
| `.claude/rules/` | Always-on writing rules |
| `.mcp.json` | Claude Code MCP servers: Fiori, UI5, ABAP ADT (community + official), draw.io |
| `opencode.json`, `.codex/config.toml` | The same MCP servers for OpenCode and Codex |
| `config/` | `.env.example` and `sandbox.properties.example` templates |
| `scripts/` | Env loading/switching and DOCX/PDF/Markdown conversion helpers |

## Setup

1. Copy the folders you need into your SAP project root, or use this repo as the project root.
2. Copy `config/.env.example` to `config/.env` and fill in credentials and local MCP server paths. `config/.env` is gitignored.
3. Copy `config/sandbox.properties.example` to `config/<env>.properties` for each SAP system.
4. Load the env into your shell, then start the agent from the same terminal:

   ```powershell
   .\scripts\load-env.ps1
   claude
   ```

5. Switch the ABAP MCP servers between systems with `scripts/use-sap-env.sh <env>` (Git Bash/WSL), then restart the agent session.

## MCP servers

- `fiori-mcp` and `ui5-mcp` run via `npx`.
- `mcp-abap-adt` (legacy, read-only) and `mcp-abap-abap-adt-api` (read/write, client 100; `-110` variant for client 110) need a local install. Point `MCP_ABAP_ADT_PATH` / `MCP_ADT_EXTENDED_PATH` at them.
- `adt-mcp-official` needs the VS Code ADT extension serving MCP on `localhost:2236` and `ADT_MCP_TOKEN` set. Only this one can create behavior definitions and service bindings.
- `drawio` needs `MCP_DRAWIO_PATH`.

Keep tokens in env vars. Never put a literal token in `.mcp.json`, `opencode.json` or `.codex/config.toml`.

## Keeping mirrors in sync

When you add or change a skill, update `.claude`, `.agents` and `.opencode` together. When you change an MCP server, update `.mcp.json`, `opencode.json` and `.codex/config.toml` together.
