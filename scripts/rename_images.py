"""
rename_images.py — Rename images in skill references to match section names.

Converts: images/p0001-img02-abc123def4.png
      to: images/{section-stem}-img{N}.png

Naming follows the sap-pm-wcm convention:
  {section-filename-stem}-img{sequential_N}.{ext}

E.g. section file "018-orders-(cs-sepm-woc-mo).md" with 2 images becomes:
  images/018-orders-(cs-sepm-woc-mo)-img1.png
  images/018-orders-(cs-sepm-woc-mo)-img2.png

Skips images already matching the pattern (idempotent).
Updates image references inside each MD file in-place.

Usage:
    python scripts/rename_images.py <references_dir>

Example:
    python scripts/rename_images.py .claude/skills/sap-eam/references
"""

import sys
import re
import shutil
from pathlib import Path

# Pattern for old-style image names: p{page}-img{N}-{hash}.{ext}
OLD_IMG_PATTERN = re.compile(r'p\d{4}-img\d{2}-[a-f0-9]{10}\.(png|jpg|jpeg|gif|svg|webp|bmp)')

# Pattern for image references in MD: ![...](images/filename)
IMG_REF_PATTERN = re.compile(r'(!\[[^\]]*\]\(images/)([^)]+)(\))')


def already_renamed(img_name: str) -> bool:
    """Check if image already follows the section-based naming pattern."""
    return not OLD_IMG_PATTERN.match(img_name)


def rename_images_for_section(md_path: Path, images_dir: Path) -> int:
    """
    Rename all images referenced in an MD file to section-based names.
    Returns number of images renamed.
    """
    text = md_path.read_text(encoding="utf-8", errors="replace")

    # Find all image references in order
    refs = list(IMG_REF_PATTERN.finditer(text))
    if not refs:
        return 0

    section_stem = md_path.stem  # e.g. "018-orders-(cs-sepm-woc-mo)"
    renames: dict[str, str] = {}  # old_name -> new_name
    img_counter = 1

    for match in refs:
        old_img_name = match.group(2)  # just the filename
        if old_img_name in renames:
            continue  # already mapped this one
        if already_renamed(old_img_name):
            continue  # already has a good name

        old_path = images_dir / old_img_name
        if not old_path.exists():
            continue

        ext = old_path.suffix  # e.g. ".png"
        new_img_name = f"{section_stem}-img{img_counter}{ext}"
        new_path = images_dir / new_img_name

        # Handle collision: if new name already exists (from previous run), skip
        if new_path.exists() and new_path != old_path:
            img_counter += 1
            new_img_name = f"{section_stem}-img{img_counter}{ext}"
            new_path = images_dir / new_img_name

        renames[old_img_name] = new_img_name
        img_counter += 1

    if not renames:
        return 0

    # Rename files
    renamed = 0
    for old_name, new_name in renames.items():
        old_path = images_dir / old_name
        new_path = images_dir / new_name
        if old_path.exists():
            shutil.move(str(old_path), str(new_path))
            renamed += 1

    # Update MD references
    def replace_ref(m: re.Match) -> str:
        old_name = m.group(2)
        new_name = renames.get(old_name, old_name)
        return f"{m.group(1)}{new_name}{m.group(3)}"

    new_text = IMG_REF_PATTERN.sub(replace_ref, text)
    if new_text != text:
        md_path.write_text(new_text, encoding="utf-8")

    return renamed


def main():
    if len(sys.argv) < 2:
        print(__doc__)
        sys.exit(1)

    refs_dir = Path(sys.argv[1])
    images_dir = refs_dir / "images"

    if not refs_dir.exists():
        print(f"Error: directory not found: {refs_dir}")
        sys.exit(1)

    if not images_dir.exists():
        print(f"No images/ directory in {refs_dir}")
        sys.exit(0)

    md_files = sorted(refs_dir.glob("*.md"))
    print(f"Processing {len(md_files)} section file(s)...")

    total = 0
    for md_path in md_files:
        count = rename_images_for_section(md_path, images_dir)
        if count:
            print(f"  {md_path.name}: {count} image(s) renamed")
        total += count

    # Report any remaining old-style images not referenced
    old_style = [f for f in images_dir.iterdir() if OLD_IMG_PATTERN.match(f.name)]
    if old_style:
        print(f"\n{len(old_style)} unreferenced old-style image(s) — deleting...")
        for f in old_style:
            f.unlink()

    print(f"\nDone: {total} image(s) renamed")


if __name__ == "__main__":
    main()
