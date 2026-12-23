"""
docx2md_batch.py — Batch convert all DOCX files to per-section Markdown.

Walks the input directory recursively, runs docx2md logic on each .docx,
writing output sections into a flat output_dir (all sections merged together).
Skips files where the output already exists (idempotent).

Usage:
    python scripts/docx2md_batch.py <input_dir> <output_dir>

Example:
    python scripts/docx2md_batch.py raw/sap_modules/mm/docx raw/sap_modules/mm/md
"""

import sys
import re
import os
import mammoth
from pathlib import Path


def safe_filename(title: str, index: int, prefix: str = "") -> str:
    clean = re.sub(r'<[^>]+>', '', title)
    safe = re.sub(r'[\\/:*?"<>|=]', '', clean)
    safe = re.sub(r'\s+', '-', safe.strip()).lower()
    safe = safe[:60].rstrip('-')
    return f"{prefix}{index:03d}-{safe}.md"


def split_by_h1(md_text: str) -> list:
    """Split markdown text at H1 boundaries."""
    sections = []
    current_title = "_preamble"
    current_lines = []
    for line in md_text.splitlines():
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


def convert_docx(docx_path: Path, output_dir: Path, section_offset: int) -> int:
    """Convert one DOCX to section MD files. Returns count of sections written."""
    print(f"  Converting: {docx_path.name}")
    with open(docx_path, "rb") as f:
        result = mammoth.convert_to_markdown(f)
    if result.messages:
        print(f"    {len(result.messages)} warning(s)")

    sections = split_by_h1(result.value)
    print(f"    {len(sections)} section(s)")

    for i, (title, content) in enumerate(sections):
        filename = safe_filename(title, section_offset + i)
        out_path = output_dir / filename
        if not out_path.exists():
            out_path.write_text(content, encoding="utf-8")
            print(f"    wrote: {filename}  ({len(content.splitlines())} lines)")
        else:
            print(f"    skip:  {filename}")

    return len(sections)


def main():
    if len(sys.argv) < 3:
        print(__doc__)
        sys.exit(1)

    input_dir = Path(sys.argv[1])
    output_dir = Path(sys.argv[2])

    if not input_dir.exists():
        print(f"Error: input directory not found: {input_dir}")
        sys.exit(1)

    output_dir.mkdir(parents=True, exist_ok=True)

    docx_files = sorted(input_dir.rglob("*.docx"))
    if not docx_files:
        print(f"No DOCX files found in {input_dir}")
        sys.exit(0)

    print(f"Found {len(docx_files)} DOCX file(s)")
    total_sections = 0
    for docx_path in docx_files:
        count = convert_docx(docx_path, output_dir, total_sections)
        total_sections += count

    print(f"\nDone: {total_sections} total section files in {output_dir}")


if __name__ == "__main__":
    main()
