"""
docx2md.py — Convert a .docx file to per-section Markdown files.

Splits the document at every Heading 1 boundary so each major section
becomes its own .md file, making them easy to reference individually.

Usage:
    python scripts/docx2md.py <input.docx> <output_dir>

Example:
    python scripts/docx2md.py raw/sap_modules/wcm/wcm.docx raw/sap_modules/wcm/sections
"""

import sys
import re
import os
import mammoth
from pathlib import Path


def safe_filename(title: str, index: int) -> str:
    # Strip HTML anchor tags that mammoth leaves in heading text
    clean = re.sub(r'<[^>]+>', '', title)
    safe = re.sub(r'[\\/:*?"<>|=]', '', clean)
    safe = re.sub(r'\s+', '-', safe.strip()).lower()
    safe = safe[:60].rstrip('-')
    return f"{index:02d}-{safe}.md"


def split_by_h1(md_text: str) -> list:
    """Split markdown text at H1 boundaries. Returns list of (title, content)."""
    sections = []
    current_title = "_preamble"
    current_lines = []

    for line in md_text.splitlines():
        # H1 is "# text" but NOT "## text"
        if re.match(r'^# [^#]', line):
            if current_lines:
                sections.append((current_title, "\n".join(current_lines)))
            current_title = line[2:].strip()
            current_lines = [line]
        else:
            current_lines.append(line)

    if current_lines:
        sections.append((current_title, "\n".join(current_lines)))

    return sections


def main():
    if len(sys.argv) < 3:
        print(__doc__)
        sys.exit(1)

    input_path = Path(sys.argv[1])
    output_dir = Path(sys.argv[2])

    if not input_path.exists():
        print(f"Error: input file not found: {input_path}")
        sys.exit(1)

    output_dir.mkdir(parents=True, exist_ok=True)

    print(f"Converting: {input_path}")
    with open(input_path, "rb") as f:
        result = mammoth.convert_to_markdown(f)

    if result.messages:
        print(f"{len(result.messages)} conversion warning(s):")
        for msg in result.messages[:10]:
            print(f"  [{msg.type}] {msg.message}")
        if len(result.messages) > 10:
            print(f"  ... and {len(result.messages) - 10} more")

    md_text = result.value
    sections = split_by_h1(md_text)
    print(f"Found {len(sections)} section(s)")

    written = []
    for i, (title, content) in enumerate(sections):
        filename = safe_filename(title, i)
        out_path = output_dir / filename
        out_path.write_text(content, encoding="utf-8")
        written.append(filename)
        print(f"  {filename}  ({len(content.splitlines())} lines)")

    # Write full combined file for quick reference
    full_path = output_dir / "_full.md"
    full_path.write_text(md_text, encoding="utf-8")
    print(f"\nFull file : {full_path}  ({len(md_text.splitlines())} lines)")
    print(f"Done       : {len(written)} section files written to {output_dir}")


if __name__ == "__main__":
    main()
