# Loads config/.env into the CURRENT PowerShell process so Claude Code's
# .mcp.json ${VAR} placeholders (e.g. ${ADT_MCP_TOKEN} for the official ADT MCP
# server) resolve when you launch `claude` from this same terminal.
#
# Usage:
#   .\scripts\load-env.ps1     # then, in the SAME terminal:
#   claude
#
# Env-var changes are process-scoped, so they persist for this terminal and are
# inherited by `claude` launched afterwards from it. (If you launch Claude Code
# from the desktop app / Start menu instead, use a persistent User env var - see
# README.md.)

param(
  [string]$EnvFile = (Join-Path $PSScriptRoot '..\config\.env')
)

if (-not (Test-Path $EnvFile)) {
  Write-Error "Env file not found: $EnvFile"
  return
}

Get-Content $EnvFile | ForEach-Object {
  $line = $_.Trim()
  if ($line -eq '' -or $line.StartsWith('#')) { return }
  $idx = $line.IndexOf('=')
  if ($idx -lt 1) { return }
  $key = $line.Substring(0, $idx).Trim()
  $val = $line.Substring($idx + 1).Trim().Trim('"').Trim("'")
  Set-Item -Path "Env:$key" -Value $val
  Write-Host "  set $key"
}

Write-Host "Loaded $EnvFile into this session. Now run: claude" -ForegroundColor Green
