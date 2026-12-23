#!/bin/bash

# CPI Sync Wrapper Script
# Automatically downloads SAP Cloud Integration packages to local directory
# Usage: ./cpi-sync.sh [--config <path>] [--no-input]

set -e

# Script directory
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
PROJECT_ROOT="$(cd "$SCRIPT_DIR/../../../.." && pwd)"
CONFIG_FILE="${SCRIPT_DIR}/cpi-sync.json"
NO_INPUT_FLAG=""

# Load .env file from multiple locations (in order of priority)
ENV_FILES=(
  "${SCRIPT_DIR}/.env"           # Local .env in script directory
  "${PROJECT_ROOT}/config/.env"  # Project-wide .env in config directory
)

for ENV_FILE in "${ENV_FILES[@]}"; do
  if [ -f "$ENV_FILE" ]; then
    set -a
    source "$ENV_FILE"
    set +a
    echo "📋 Loaded environment from: $ENV_FILE"
    break
  fi
done

# Parse arguments
while [[ $# -gt 0 ]]; do
  case $1 in
    -c|--config)
      CONFIG_FILE="$2"
      shift 2
      ;;
    --no-input)
      NO_INPUT_FLAG="--no-input"
      shift
      ;;
    -h|--help)
      echo "CPI Sync Wrapper"
      echo "Usage: $0 [OPTIONS]"
      echo ""
      echo "Options:"
      echo "  -c, --config <path>    Path to cpi-sync.json config file (default: ./cpi-sync.json)"
      echo "  --no-input             Disable interactive features"
      echo "  -h, --help             Show this help message"
      exit 0
      ;;
    *)
      echo "Unknown option: $1"
      echo "Use -h or --help for usage information"
      exit 1
      ;;
  esac
done

# Validate config file exists
if [ ! -f "$CONFIG_FILE" ]; then
  echo "❌ Error: Config file not found at $CONFIG_FILE"
  exit 1
fi

# Detect OS and get the correct executable
if [[ "$OSTYPE" == "msys" || "$OSTYPE" == "cygwin" || "$OSTYPE" == "win32" ]]; then
  # Windows (Git Bash / MSYS)
  EXECUTABLE="${SCRIPT_DIR}/cpisync.exe"
  if [ ! -f "$EXECUTABLE" ]; then
    echo "❌ Error: cpisync.exe not found in $SCRIPT_DIR"
    exit 1
  fi
else
  # Linux / macOS - check if cpisync binary exists
  EXECUTABLE="${SCRIPT_DIR}/cpisync"
  if [ ! -f "$EXECUTABLE" ]; then
    echo "❌ Error: cpisync binary not found in $SCRIPT_DIR"
    echo "Please download the appropriate binary for your OS from:"
    echo "https://github.com/pizug/cpi-sync/releases"
    exit 1
  fi
fi

# Inject absolute local_dir into a temp config (so the repo config stays portable)
# Convert to Windows path for cpisync.exe on Windows
if [[ "$OSTYPE" == "msys" || "$OSTYPE" == "cygwin" ]]; then
  OUTPUT_DIR="$(cygpath -m "${PROJECT_ROOT}/src/cpi")"
else
  OUTPUT_DIR="${PROJECT_ROOT}/src/cpi"
fi
TEMP_CONFIG=$(mktemp --suffix=.json)
trap "rm -f '$TEMP_CONFIG'" EXIT
awk -v uri="$CPI_URI" -v id="$CPI_CLIENT_ID" -v token="$CPI_TOKEN_URI" -v dir="$OUTPUT_DIR" '
  { gsub(/\$\{CPI_URI\}/, uri)
    gsub(/\$\{CPI_CLIENT_ID\}/, id)
    gsub(/\$\{CPI_TOKEN_URI\}/, token)
    if ($0 ~ /"local_dir"/) $0 = "    \"local_dir\": \"" dir "\","
    print }
' "$CONFIG_FILE" > "$TEMP_CONFIG"

# Log configuration info
echo "📦 CPI Sync Starting"
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
echo "Config file: $CONFIG_FILE"
echo "Output dir:  $OUTPUT_DIR"
echo "Executable:  $EXECUTABLE"
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"

# Run cpisync with temp config
if [ -z "$NO_INPUT_FLAG" ]; then
  "$EXECUTABLE" --config "$TEMP_CONFIG"
else
  "$EXECUTABLE" --config "$TEMP_CONFIG" $NO_INPUT_FLAG
fi

# Check exit status
if [ $? -eq 0 ]; then
  echo ""
  echo "✅ CPI Sync completed successfully"
else
  echo ""
  echo "❌ CPI Sync failed"
  exit 1
fi
