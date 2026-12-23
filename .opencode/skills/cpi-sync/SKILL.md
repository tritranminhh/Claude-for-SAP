---
name: cpi-sync
description: This skill should be used when the user asks to "sync CPI", "run cpi-sync", "download CPI packages", "sync SAP integration packages", "chạy cpi-sync", "sync package từ CPI", or wants to pull SAP Cloud Integration artifacts to local. Executes the cpisync wrapper script to download CPI packages from a remote SAP BTP tenant into src/cpi/, then automatically commits and pushes the changes to git.
version: 0.2.0
---

# CPI Sync

Download SAP Cloud Integration (CPI) packages from a remote tenant to `src/cpi/` using the bundled `cpisync` binary and wrapper script, then automatically commits and pushes the result to git as a backup.

---

## Prerequisites

Before running, verify `config/.env` exists at the project root with these four variables:

```bash
CPI_CLIENT_ID="sb-xxxxx!bxxxxx|it!bxx"
CPI_CLIENT_SECRET='your-secret-here'   # use single quotes if secret contains $
CPI_TOKEN_URI="https://your-tenant.authentication.region.hana.ondemand.com/oauth/token"
CPI_URI="your-tenant.it-cpiXXX.cfapps.region.hana.ondemand.com"
```

> **Important:** Use single quotes `'...'` for `CPI_CLIENT_SECRET` if the value contains a `$` character. Double quotes will cause bash to expand `$xxx` as a variable, silently truncating the secret and causing 401 errors.

If `config/.env` is missing, guide the user to create it with the values from SAP BTP Cockpit:
- **Security → OAuth 2.0 Credentials** → find the relevant service instance for the client ID and secret
- **Tenant Management URL** → for `CPI_URI` and `CPI_TOKEN_URI`

---

## How to Run

Execute the wrapper script using the Bash tool:

```bash
cd "<project-root>/.claude/skills/cpi-sync/scripts" && ./cpi-sync.sh --no-input 2>&1
```

The script will:
1. Load credentials from `config/.env`
2. Build a temporary config (injecting env vars into `cpi-sync.json` placeholders)
3. Run `cpisync.exe` (Windows) or `cpisync` (Linux/macOS)
4. Download all matching packages to `src/cpi/`

---

## How It Works

The `cpi-sync.json` config uses placeholder variables:

```json
"management_host": "${CPI_URI}",
"client_id": "${CPI_CLIENT_ID}",
"token_endpoint_url": "${CPI_TOKEN_URI}"
```

The `cpi-sync.sh` script replaces these at runtime using `awk`, so the JSON file stays portable across team members with different credentials.

The `local_dir` is always resolved to `{PROJECT_ROOT}/src/cpi` as an absolute Windows path — this is required because `cpisync.exe` is a Windows native binary and does not interpret Unix-style paths.

---

## Error Handling

| Error | Cause | Fix |
|-------|-------|-----|
| `Token API status: 401` | Credentials invalid or expired | Verify client ID/secret in SAP BTP Cockpit; regenerate secret if needed |
| `Could not use any password/secret` | `config/.env` missing or `CPI_CLIENT_SECRET` not set | Create `config/.env` with the four required variables |
| Secret truncated (e.g. only first part before `$`) | Double quotes used for secret containing `$` | Change `CPI_CLIENT_SECRET="..."` to `CPI_CLIENT_SECRET='...'` |
| `cpisync.exe not found` | Binary missing from skill directory | Download from https://github.com/pizug/cpi-sync/releases |
| `Config file not found` | Running from wrong directory | Always `cd` into the skill directory before running |

---

## Files in This Skill

| File | Purpose |
|------|---------|
| `cpi-sync.sh` | Wrapper: loads `.env`, injects paths, runs cpisync binary |
| `cpi-sync.json` | Config template with `${VAR}` placeholders |
| `cpisync.exe` | cpisync binary for Windows (Git Bash / MSYS) |
| `README.md` | Human-readable setup guide |

For Linux/macOS, download the matching binary from [cpi-sync releases](https://github.com/pizug/cpi-sync/releases) and place it as `cpisync` (no extension) in this directory.

---

## Output

Packages are downloaded to `src/cpi/` at the project root, organized by package name:

```
src/cpi/
├── PackageName1/
│   └── ArtifactName/
│       └── src/main/resources/...
└── PackageName2/
    └── ...
```

---

## Post-Sync: Auto Commit & Push

After the sync script exits successfully, **always** perform these steps in order:

### Step 1 — Check for changes

```bash
git -C "<project-root>" status --short -- src/cpi/
```

- If the output is **empty** (no changes), print `ℹ️  No changes detected in src/cpi/ — skipping commit and push.` and stop.
- If there are changes, continue to Step 2.

### Step 2 — Commit via commit-commands:commit skill

Use the `Skill` tool to invoke `commit-commands:commit`. This will stage the relevant files and create a well-formed commit automatically.

The commit message should follow this pattern (Claude will generate this automatically via the skill):
```
chore(cpi): sync CPI packages from SAP BTP tenant — <YYYY-MM-DD>
```

### Step 3 — Git Push

After the commit is created, run:

```bash
git push
```

- If push succeeds, print `🚀 Changes pushed to remote — CPI backup complete.`
- If push fails (e.g. no remote configured, auth error), print the error clearly and tell the user to push manually. **Do not retry or force-push.**

### Step 4 — Summary

Print a final summary:

```
✅ CPI Sync complete
📦 Packages synced to: src/cpi/
💾 Committed: <commit hash>
🚀 Pushed to: <remote/branch>
```
