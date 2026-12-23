"""
extract_images.py — Extract base64-encoded images from Markdown files.

mammoth embeds images as data URIs: ![alt](data:image/png;base64,<data>)
This script finds all such occurrences, saves each image as a file in
an `images/` subdirectory, and rewrites the MD to use relative file paths.

Usage:
    python scripts/extract_images.py <md_dir>

Example:
    python scripts/extract_images.py raw/sap_modules/mm/md
"""

import sys
import re
import base64
import hashlib
from pathlib import Path

# Match: ![alt text](data:image/TYPE;base64,BASE64DATA)
BASE64_IMG_PATTERN = re.compile(
    r'!\[([^\]]*)\]\(data:image/([a-zA-Z+]+);base64,([A-Za-z0-9+/=\s]+)\)'
)


def get_extension(mime_subtype: str) -> str:
    mapping = {"jpeg": "jpg", "jpg": "jpg", "png": "png", "gif": "gif",
               "svg+xml": "svg", "webp": "webp", "bmp": "bmp"}
    return mapping.get(mime_subtype.lower(), "png")


def extract_images_from_file(md_path: Path, images_dir: Path) -> int:
    """Extract base64 images from one MD file. Returns count replaced."""
    text = md_path.read_text(encoding="utf-8")
    matches = list(BASE64_IMG_PATTERN.finditer(text))
    if not matches:
        return 0

    images_dir.mkdir(parents=True, exist_ok=True)
    replacements = 0

    def replace_match(m: re.Match) -> str:
        alt = m.group(1)
        mime_sub = m.group(2)
        b64_data = re.sub(r'\s', '', m.group(3))  # strip whitespace from base64

        try:
            img_bytes = base64.b64decode(b64_data)
        except Exception:
            return m.group(0)  # leave unchanged on decode error

        # Use hash of content for stable, deduped filenames
        content_hash = hashlib.md5(img_bytes).hexdigest()[:10]
        ext = get_extension(mime_sub)
        img_filename = f"{md_path.stem}-{content_hash}.{ext}"
        img_path = images_dir / img_filename

        if not img_path.exists():
            img_path.write_bytes(img_bytes)

        # Relative path from MD file to image
        rel_path = f"images/{img_filename}"
        return f"![{alt}]({rel_path})"

    new_text, count = BASE64_IMG_PATTERN.subn(replace_match, text)
    if count > 0:
        md_path.write_text(new_text, encoding="utf-8")
        print(f"  {md_path.name}: {count} image(s) extracted")

    return count


def main():
    if len(sys.argv) < 2:
        print(__doc__)
        sys.exit(1)

    md_dir = Path(sys.argv[1])
    if not md_dir.exists():
        print(f"Error: directory not found: {md_dir}")
        sys.exit(1)

    images_dir = md_dir / "images"
    md_files = sorted(md_dir.glob("*.md"))
    if not md_files:
        print(f"No .md files found in {md_dir}")
        sys.exit(0)

    print(f"Processing {len(md_files)} MD file(s)...")
    total = 0
    for md_path in md_files:
        total += extract_images_from_file(md_path, images_dir)

    print(f"\nDone: {total} image(s) extracted to {images_dir}")


if __name__ == "__main__":
    main()
