"""
fix_hyperlinks.py — Replace external SAP hyperlinks with local MD references.

SAP help docs contain links like:
  https://help.sap.com/docs/.../topic-name
  https://help.sap.com/viewer/...

This script builds a heading-slug index across all MD files in the directory,
then replaces any http(s) link whose anchor text matches a local heading
with a relative local reference (e.g., [Text](filename.md#heading-slug)).

Links that cannot be mapped locally are left unchanged.

Usage:
    python scripts/fix_hyperlinks.py <md_dir>

Example:
    python scripts/fix_hyperlinks.py raw/sap_modules/mm/md
"""

import sys
import re
from pathlib import Path


def heading_to_slug(heading: str) -> str:
    """Convert heading text to GitHub-style anchor slug."""
    slug = heading.lower().strip()
    slug = re.sub(r'[^a-z0-9\s-]', '', slug)
    slug = re.sub(r'\s+', '-', slug)
    return slug.strip('-')


def build_heading_index(md_dir: Path) -> dict[str, tuple[str, str]]:
    """
    Build index: {heading_text_lower: (filename, slug)}
    For each heading found across all MD files.
    """
    index: dict[str, tuple[str, str]] = {}
    for md_path in sorted(md_dir.glob("*.md")):
        text = md_path.read_text(encoding="utf-8")
        for line in text.splitlines():
            m = re.match(r'^#{1,6}\s+(.+)', line)
            if m:
                heading = m.group(1).strip()
                key = heading.lower()
                if key not in index:
                    slug = heading_to_slug(heading)
                    index[key] = (md_path.name, slug)
    return index


def fix_links_in_file(md_path: Path, heading_index: dict) -> int:
    """Replace external links with local refs where possible. Returns count."""
    text = md_path.read_text(encoding="utf-8")

    # Match Markdown links: [link text](url)
    link_pattern = re.compile(r'\[([^\]]+)\]\((https?://[^)]+)\)')
    count = 0

    def replace_link(m: re.Match) -> str:
        nonlocal count
        link_text = m.group(1)
        key = link_text.lower().strip()

        if key in heading_index:
            filename, slug = heading_index[key]
            count += 1
            return f"[{link_text}]({filename}#{slug})"

        return m.group(0)  # leave unchanged

    new_text = link_pattern.sub(replace_link, text)
    if count > 0:
        md_path.write_text(new_text, encoding="utf-8")
        print(f"  {md_path.name}: {count} link(s) localized")

    return count


def main():
    if len(sys.argv) < 2:
        print(__doc__)
        sys.exit(1)

    md_dir = Path(sys.argv[1])
    if not md_dir.exists():
        print(f"Error: directory not found: {md_dir}")
        sys.exit(1)

    md_files = sorted(md_dir.glob("*.md"))
    if not md_files:
        print(f"No .md files found in {md_dir}")
        sys.exit(0)

    print(f"Building heading index from {len(md_files)} file(s)...")
    heading_index = build_heading_index(md_dir)
    print(f"  {len(heading_index)} unique headings indexed")

    print("Fixing hyperlinks...")
    total = 0
    for md_path in md_files:
        total += fix_links_in_file(md_path, heading_index)

    print(f"\nDone: {total} link(s) localized across all files")


if __name__ == "__main__":
    main()
