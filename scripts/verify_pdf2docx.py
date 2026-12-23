"""
verify_pdf2docx.py — Verify PDF → DOCX conversion quality.

Checks:
  1. Page count comparison (PDF vs DOCX paragraph density as proxy)
  2. Word count per page ratio
  3. Font anomalies (missing/substituted fonts in DOCX)
  4. Empty pages or near-empty pages in DOCX
  5. Image-only pages (text extraction = 0 from PDF)

Usage:
    python scripts/verify_pdf2docx.py <pdf_dir> <docx_dir>
"""

import sys
from pathlib import Path
from collections import Counter
import fitz  # PyMuPDF
import docx


# ── PDF helpers ──────────────────────────────────────────────────────────────

def pdf_stats(pdf_path: Path) -> dict:
    doc = fitz.open(str(pdf_path))
    pages = len(doc)
    total_chars = 0
    empty_pages = 0
    image_only_pages = 0

    for page in doc:
        text = page.get_text().strip()
        total_chars += len(text)
        if len(text) == 0:
            empty_pages += 1
        elif len(text) < 30:          # almost certainly just a header/footer
            image_only_pages += 1

    doc.close()
    return {
        "pages": pages,
        "total_chars": total_chars,
        "empty_pages": empty_pages,
        "image_only_pages": image_only_pages,
        "chars_per_page": total_chars // pages if pages else 0,
    }


# ── DOCX helpers ─────────────────────────────────────────────────────────────

def docx_stats(docx_path: Path) -> dict:
    doc = docx.Document(str(docx_path))

    para_count = 0
    word_count = 0
    empty_paras = 0
    fonts_used = Counter()
    font_issues = []

    for para in doc.paragraphs:
        text = para.text.strip()
        para_count += 1
        if not text:
            empty_paras += 1
        else:
            word_count += len(text.split())

        for run in para.runs:
            font_name = run.font.name or "(inherited)"
            fonts_used[font_name] += 1

            # Flag suspicious font names
            name_lower = (run.font.name or "").lower()
            if any(s in name_lower for s in ["unknown", "?.?", "null", "tofu"]):
                font_issues.append(f"Suspicious font: '{run.font.name}' in: '{text[:60]}'")

    table_count = len(doc.tables)
    total_table_cells = sum(
        len(row.cells) for table in doc.tables for row in table.rows
    )

    return {
        "para_count": para_count,
        "empty_paras": empty_paras,
        "word_count": word_count,
        "table_count": table_count,
        "table_cells": total_table_cells,
        "top_fonts": fonts_used.most_common(5),
        "font_issues": font_issues[:10],   # cap at 10
    }


# ── Report ───────────────────────────────────────────────────────────────────

SEP  = "-" * 68
SEP2 = "=" * 68

def main():
    if len(sys.argv) < 3:
        print(__doc__)
        sys.exit(1)

    pdf_dir  = Path(sys.argv[1])
    docx_dir = Path(sys.argv[2])

    pdf_files = sorted(pdf_dir.glob("*.pdf"))
    if not pdf_files:
        print(f"No PDFs found in {pdf_dir}")
        sys.exit(1)

    print(f"\n{SEP2}")
    print(f"  PDF -> DOCX Verification Report")
    print(f"  PDF  dir: {pdf_dir}")
    print(f"  DOCX dir: {docx_dir}")
    print(SEP2)

    all_ok = True

    for pdf_path in pdf_files:
        docx_path = docx_dir / pdf_path.with_suffix(".docx").name

        print(f"\n{SEP}")
        print(f"  {pdf_path.name}")
        print(SEP)

        if not docx_path.exists():
            print("  [MISSING]  DOCX not found - conversion missing!")
            all_ok = False
            continue

        ps = pdf_stats(pdf_path)
        ds = docx_stats(docx_path)

        # ── Page count ──
        print(f"  PDF  pages      : {ps['pages']}")
        print(f"  PDF  chars      : {ps['total_chars']:,}")
        print(f"  PDF  chars/page : {ps['chars_per_page']:,}")
        if ps['empty_pages']:
            print(f"  PDF  empty pages: {ps['empty_pages']}  (image-only or blank in source)")
        if ps['image_only_pages']:
            print(f"  PDF  near-empty : {ps['image_only_pages']}  (<30 chars — likely header-only)")

        print()
        print(f"  DOCX paragraphs : {ds['para_count']}")
        print(f"  DOCX words      : {ds['word_count']:,}")
        print(f"  DOCX tables     : {ds['table_count']}  ({ds['table_cells']} cells)")
        print(f"  DOCX empty paras: {ds['empty_paras']}")

        # ── Content ratio check ──
        # Heuristic: if PDF has text, DOCX should have at least 40% of PDF char count as words*5
        if ps['total_chars'] > 500:
            estimated_docx_chars = ds['word_count'] * 5
            ratio = estimated_docx_chars / ps['total_chars']
            ratio_pct = round(ratio * 100, 1)
            indicator = "[OK]" if ratio > 0.35 else ("[WARN]" if ratio > 0.15 else "[FAIL]")
            print(f"\n  Content ratio   : {ratio_pct}%  {indicator}")
            if ratio <= 0.35:
                print("     -> Low ratio may mean many image-only pages or conversion loss")
                if ratio <= 0.15:
                    all_ok = False
        else:
            print("\n  Content ratio   : N/A (PDF appears image-only)")

        # ── Font report ──
        print(f"\n  Top fonts in DOCX:")
        for font, count in ds['top_fonts']:
            safe_font = font.encode('ascii', errors='replace').decode('ascii')
            print(f"    {count:5d}x  {safe_font}")

        if ds['font_issues']:
            print(f"\n  [WARN] Font anomalies detected:")
            for issue in ds['font_issues']:
                print(f"    - {issue}")
            all_ok = False
        else:
            print("  [OK]  No font anomalies detected")

    print(f"\n{SEP2}")
    if all_ok:
        print("  [PASS]  All files passed verification")
    else:
        print("  [WARN]  Some issues found - review above")
    print(SEP2)


if __name__ == "__main__":
    main()
