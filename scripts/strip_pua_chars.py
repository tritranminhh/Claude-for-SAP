"""
strip_pua_chars.py — Remove Unicode Private Use Area characters from MD files.

SAP PDF help docs embed icon-font glyphs (U+E000–F8FF) that appear as:
  - Admonition markers before "Note", "Tip", "Caution", "Example" headings
  - Inline UI icons in text like "click <icon> (Settings)"

These render as garbage when extracted as plain text.

Usage:
    python scripts/strip_pua_chars.py <directory>

Example:
    python scripts/strip_pua_chars.py .claude/skills/sap-eam/references
    python scripts/strip_pua_chars.py raw/sap_modules/mm/md_v2
"""

import re
import sys
from pathlib import Path

# Unicode Private Use Area: U+E000-U+F8FF (SAP icon font glyphs)
PUA_RE = re.compile("[-]")


def strip_file(md_path: Path) -> int:
    """Strip PUA chars from a single MD file. Returns number of chars removed."""
    text = md_path.read_text(encoding="utf-8", errors="replace")
    cleaned = PUA_RE.sub("", text)
    # Collapse multiple spaces left after removal (within a line only)
    cleaned = re.sub(r'[ \t]{2,}', ' ', cleaned)
    if cleaned == text:
        return 0
    removed = len(text) - len(cleaned)
    md_path.write_text(cleaned, encoding="utf-8")
    return removed


def main():
    if len(sys.argv) < 2:
        print(__doc__)
        sys.exit(1)

    target = Path(sys.argv[1])
    if not target.exists():
        print(f"Error: not found: {target}")
        sys.exit(1)

    md_files = sorted(target.glob("*.md"))
    print(f"Processing {len(md_files)} file(s) in {target}...")

    total_files = 0
    total_chars = 0
    for md_path in md_files:
        n = strip_file(md_path)
        if n:
            total_files += 1
            total_chars += n

    print(f"Done: {total_chars} PUA char(s) removed from {total_files} file(s)")


if __name__ == "__main__":
    main()
