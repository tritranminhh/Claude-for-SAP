"""
pdf2docx_batch.py — Batch convert all PDFs in a directory to DOCX.

Walks the input directory recursively, converts each .pdf to .docx,
preserving subdirectory structure in the output directory.
Skips files where the .docx already exists (idempotent).

Usage:
    python scripts/pdf2docx_batch.py <input_dir> <output_dir>

Example:
    python scripts/pdf2docx_batch.py raw/sap_modules/mm raw/sap_modules/mm/docx
"""

import sys
from pathlib import Path
from pdf2docx import Converter


def convert_pdf_to_docx(pdf_path: Path, docx_path: Path) -> bool:
    """Convert a single PDF to DOCX. Returns True on success."""
    docx_path.parent.mkdir(parents=True, exist_ok=True)
    try:
        cv = Converter(str(pdf_path))
        cv.convert(str(docx_path), start=0, end=None)
        cv.close()
        return True
    except Exception as e:
        print(f"  ERROR: {e}")
        return False


def main():
    if len(sys.argv) < 3:
        print(__doc__)
        sys.exit(1)

    input_dir = Path(sys.argv[1])
    output_dir = Path(sys.argv[2])

    if not input_dir.exists():
        print(f"Error: input directory not found: {input_dir}")
        sys.exit(1)

    pdf_files = sorted(input_dir.rglob("*.pdf"))
    if not pdf_files:
        print(f"No PDF files found in {input_dir}")
        sys.exit(0)

    print(f"Found {len(pdf_files)} PDF file(s)")
    ok = skipped = failed = 0

    for pdf_path in pdf_files:
        # Preserve relative subdirectory structure
        rel = pdf_path.relative_to(input_dir)
        docx_path = output_dir / rel.with_suffix(".docx")

        if docx_path.exists():
            print(f"  SKIP  {rel}  (already converted)")
            skipped += 1
            continue

        print(f"  CONV  {rel}")
        if convert_pdf_to_docx(pdf_path, docx_path):
            size_kb = docx_path.stat().st_size // 1024
            print(f"        -> {docx_path.name}  ({size_kb} KB)")
            ok += 1
        else:
            failed += 1

    print(f"\nDone: {ok} converted, {skipped} skipped, {failed} failed")
    if failed:
        sys.exit(1)


if __name__ == "__main__":
    main()
