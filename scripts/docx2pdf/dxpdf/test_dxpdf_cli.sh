#!/bin/bash
# Test dxpdf CLI binary for DOCX to PDF conversion

set -e

if ! command -v dxpdf &> /dev/null; then
    echo "ERROR: dxpdf binary not found in PATH"
    echo "Install with: cargo install dxpdf"
    echo "Or download from: https://github.com/nerdy-pro/dxpdf/releases"
    exit 1
fi

if [ $# -lt 1 ]; then
    echo "Usage: $0 <input.docx> [output.pdf]"
    exit 1
fi

INPUT="$1"
OUTPUT="${2:-${INPUT%.docx}.pdf}"

if [ ! -f "$INPUT" ]; then
    echo "ERROR: Input file not found: $INPUT"
    exit 1
fi

echo "Converting: $(basename "$INPUT")"
echo "Output: $(basename "$OUTPUT")"

START=$(date +%s%3N)
dxpdf "$INPUT" "$OUTPUT"
END=$(date +%s%3N)
ELAPSED=$((END - START))

if [ -f "$OUTPUT" ]; then
    SIZE=$(du -h "$OUTPUT" | cut -f1)
    echo "✓ Success! Generated $SIZE in ${ELAPSED}ms"
    echo ""
    echo "Output: $OUTPUT"
else
    echo "ERROR: Conversion failed - output file not created"
    exit 1
fi
