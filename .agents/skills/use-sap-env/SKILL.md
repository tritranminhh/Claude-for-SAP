---
name: use-sap-env
description: Switch SAP ABAP MCP servers to a target environment (non-prd, sandbox, or sandbox_77). Use when user wants to switch SAP environment, change SAP server, connect to a different SAP system, or types "/use-sap-env".
---

# use-sap-env

Switches both MCP ABAP servers (`mcp-abap-adt` and `mcp-abap-abap-adt-api`) to point at a different SAP environment by rewriting their `.env` files.

## Usage

```
/use-sap-env <env>
```

Available environments: `non-prd`, `sandbox`, `sandbox_77`

## What to do

1. Parse `<env>` from the user's argument. If missing, ask: "Which environment? `non-prd`, `sandbox`, or `sandbox_77`"
2. Run the switch script from the project root:

```bash
bash "$(git rev-parse --show-toplevel)/scripts/use-sap-env.sh" <env>
```

3. Show the full script output to the user.
4. If successful, remind: **Restart Claude Code now to reload MCP servers** (`/quit` then reopen, or use the desktop app restart shortcut).
5. If it fails, show the error and check:
   - Does `config/<env>.properties` exist?
   - Does `config/.env` have the required credentials?

## Environments

| Env | Purpose | Host |
|-----|---------|------|
| `non-prd` | Non-production (DEV/QA systems) | your-dev-host |
| `sandbox` | Sandbox server 78 / isolated testing | your-sandbox-host |
| `sandbox_77` | Sandbox server 77 / isolated testing | your-sandbox-77-host |
