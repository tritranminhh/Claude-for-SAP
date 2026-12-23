# Claude for SAP

See `AGENTS.md` for repo mechanics and `README.md` for setup.

- Load the matching skill from `.claude/skills/` before SAP-heavy work.
- Local ABAP files are not connected to SAP. Change SAP objects only through the ABAP MCP servers, always with a transport request, and ask before creating one.
- Never print or commit `config/.env` or real `config/*.properties`.
