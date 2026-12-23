"""
pdf2md_direct.py — Convert PDF directly to Markdown using PyMuPDF with heading detection.

Uses font size analysis to identify headings:
  - Largest fonts -> H1
  - Second largest -> H2
  - Body text -> paragraph

Splits output at H1 boundaries into separate section files.
Extracts and saves embedded images.

Usage:
    python scripts/pdf2md_direct.py <input.pdf> <output_dir>

Example:
    python scripts/pdf2md_direct.py "raw/sap_modules/mm/1. Overview.pdf" raw/sap_modules/mm/md
"""

import sys
import re
import hashlib
from pathlib import Path
from collections import Counter
import fitz  # PyMuPDF


# Strip Unicode Private Use Area chars (SAP icon-font glyphs, U+E000–F8FF)
# These appear as admonition markers (Note, Tip, Caution) and inline UI icons.
_PUA_RE = re.compile("[-]")


def _clean(text: str) -> str:
    """Remove PUA chars and collapse resulting double spaces."""
    t = _PUA_RE.sub("", text)
    return re.sub(r'[ \t]{2,}', ' ', t).strip()


# --- Font size thresholds (determined from SAP help PDF analysis) ---
# SAP docs typically: body ~9-10pt, H2 ~11-12pt, H1 ~14-16pt

# Generic subsection headings that SAP repeats across every topic.
# These are H2-level in meaning even if rendered at H1 font size.
GENERIC_HEADINGS = {
    # Standard SAP help doc subsections
    "purpose", "integration", "features", "key features", "use",
    "definition", "structure", "constraints", "prerequisites",
    "related information", "more information", "note", "notes",
    "procedure", "result", "context", "background information",
    "implementation considerations", "additional functions",
    "additional information", "example", "examples",
    # API / OData doc subsections
    "request", "response", "sample code", "properties",
    "supported operations", "service response", "remember",
    "service structure", "activities", "technical details",
    "error handling", "service group publishing", "results",
    "next steps", "header parameters", "request body",
    "response body", "status codes", "path parameters",
    "query parameters", "request headers", "response headers",
    "schema", "type", "description", "overview", "attribute",
    "attributes", "parameter", "parameters", "payload",
    "http methods", "authorization", "authentication",
    # SAP callout / admonition boxes
    "note", "tip", "caution", "warning", "recommendation",
    "restriction", "remember", "important",
    # Maintenance process phase names (subsections of phase-based process)
    "initiation", "screening", "approval", "preparation",
    "execution", "post-execution", "completion", "dispatch",
    "scheduling", "confirmation", "settlement", "closing",
    # Common subsection titles
    "customizing settings", "available business transactions",
    "system statuses", "status", "statuses",
    "configuration", "settings", "setup",
}

def analyze_font_sizes(doc: fitz.Document) -> tuple[float, float, float]:
    """
    Scan first N pages and collect font size distribution.
    Returns (h1_min, h2_min, body_max) thresholds.
    """
    size_counts: Counter = Counter()
    for page_num in range(min(10, len(doc))):
        page = doc[page_num]
        blocks = page.get_text("dict")["blocks"]
        for block in blocks:
            if block["type"] != 0:  # 0 = text block
                continue
            for line in block.get("lines", []):
                for span in line.get("spans", []):
                    size = round(span["size"], 1)
                    text = span["text"].strip()
                    if text:
                        size_counts[size] += len(text)

    if not size_counts:
        return (14.0, 11.0, 10.0)

    # Body text = most common size
    body_size = size_counts.most_common(1)[0][0]
    # Headings = sizes significantly larger than body
    all_sizes = sorted(size_counts.keys(), reverse=True)
    h1_candidates = [s for s in all_sizes if s > body_size * 1.3]
    h2_candidates = [s for s in all_sizes if body_size * 1.1 < s <= body_size * 1.3]

    h1_min = min(h1_candidates) if h1_candidates else body_size * 1.3
    h2_min = min(h2_candidates) if h2_candidates else body_size * 1.1

    return (h1_min, h2_min, body_size)


def classify_span(size: float, h1_min: float, h2_min: float) -> str:
    if size >= h1_min:
        return "h1"
    if size >= h2_min:
        return "h2"
    return "body"


def safe_filename(title: str, index: int) -> str:
    clean = re.sub(r'[\\/:*?"<>|=]', '', title)
    clean = re.sub(r'\s+', '-', clean.strip()).lower()
    clean = clean[:60].rstrip('-')
    return f"{index:03d}-{clean}.md"


def render_table_md(tab) -> str:
    """Render a fitz table object as a GFM markdown table string."""
    rows = tab.extract()
    if not rows:
        return ""
    # Clean cells: collapse newlines, strip whitespace, replace None, strip PUA
    cleaned = []
    for row in rows:
        cells = [_clean(re.sub(r'\s+', ' ', (c or ""))) for c in row]
        if any(cells):
            cleaned.append(cells)
    if not cleaned:
        return ""
    n_cols = max(len(r) for r in cleaned)
    # Pad every row to same width
    padded = [r + [""] * (n_cols - len(r)) for r in cleaned]
    # Escape pipe chars inside cells
    escaped = [[c.replace("|", "\\|") for c in r] for r in padded]
    header = escaped[0]
    sep = ["---"] * n_cols
    lines = ["| " + " | ".join(header) + " |",
             "| " + " | ".join(sep) + " |"]
    for row in escaped[1:]:
        lines.append("| " + " | ".join(row) + " |")
    return "\n".join(lines)


def extract_page_content(page: fitz.Page, h1_min: float, h2_min: float,
                          images_dir: Path, page_num: int) -> list[tuple[str, str]]:
    """
    Extract text, tables, and images from a page.
    Returns list of (type, content): type is 'h1', 'h2', 'body', 'image', 'table'.
    Items are sorted by y-position (top-to-bottom reading order).
    """
    # (y_pos, type, content)
    items: list[tuple[float, str, str]] = []

    # --- Tables: detect grid structure, render as markdown ---
    tab_rects: list[fitz.Rect] = []
    try:
        tabs = page.find_tables()
        for tab in tabs.tables:
            md = render_table_md(tab)
            if md:
                y = tab.bbox[1]
                items.append((y, "table", md))
                tab_rects.append(fitz.Rect(tab.bbox))
    except Exception:
        pass

    # --- Images ---
    image_list = page.get_images(full=True)
    for img_index, img_info in enumerate(image_list):
        xref = img_info[0]
        try:
            base_image = page.parent.extract_image(xref)
            img_bytes = base_image["image"]
            ext = base_image["ext"]
            content_hash = hashlib.md5(img_bytes).hexdigest()[:10]
            img_filename = f"p{page_num:04d}-img{img_index:02d}-{content_hash}.{ext}"
            img_path = images_dir / img_filename
            if not img_path.exists():
                img_path.write_bytes(img_bytes)
            # Place images after all text on page (large y offset)
            items.append((1e9 + img_index, "image", f"images/{img_filename}"))
        except Exception:
            pass

    # --- Text blocks (skip blocks that overlap with a detected table) ---
    blocks = page.get_text("dict", sort=True)["blocks"]
    for block in blocks:
        if block["type"] != 0:
            continue
        # Skip text blocks whose area is inside a table
        if tab_rects:
            br = fitz.Rect(block["bbox"])
            if any(br.intersects(tr) for tr in tab_rects):
                continue

        block_lines = []
        max_size = 0.0
        for line in block.get("lines", []):
            line_text = ""
            line_size = 0.0
            for span in line.get("spans", []):
                text = span["text"]
                size = span["size"]
                if text.strip():
                    line_text += text
                    line_size = max(line_size, size)
            if line_text.strip():
                block_lines.append((line_text.strip(), line_size))
                max_size = max(max_size, line_size)

        if not block_lines:
            continue

        dominant_type = classify_span(max_size, h1_min, h2_min)
        full_text = _clean(" ".join(t for t, _ in block_lines))

        if re.match(r'^\d+/\d+/\d+', full_text.strip()):
            continue
        if re.match(r'^\d+$', full_text.strip()):
            continue
        # SAP Help Portal boilerplate footer (e.g. "2 This is custom documentation...")
        if re.match(r'^\d+\s+This is custom documentation', full_text.strip()):
            continue

        y = block["bbox"][1]
        items.append((y, dominant_type, full_text))

    items.sort(key=lambda x: x[0])
    return [(t, c) for _, t, c in items]


def convert_pdf_to_sections(pdf_path: Path, output_dir: Path) -> list[str]:
    """Convert PDF to MD section files. Returns list of written filenames."""
    output_dir.mkdir(parents=True, exist_ok=True)
    images_dir = output_dir / "images"
    images_dir.mkdir(exist_ok=True)

    doc = fitz.open(str(pdf_path))
    print(f"  Pages: {len(doc)}")

    h1_min, h2_min, body_size = analyze_font_sizes(doc)
    print(f"  Font thresholds — H1>={h1_min:.1f}pt  H2>={h2_min:.1f}pt  body~{body_size:.1f}pt")

    # Collect all items from all pages
    all_items: list[tuple[str, str]] = []
    for page_num in range(len(doc)):
        items = extract_page_content(doc[page_num], h1_min, h2_min, images_dir, page_num)
        all_items.extend(items)
    doc.close()

    # Split into sections at H1 boundaries
    sections: list[tuple[str, list]] = []
    current_title = "_preamble"
    current_items: list[tuple[str, str]] = []

    for item_type, content in all_items:
        is_h1 = item_type == "h1" and content.strip()
        # Demote generic headings from split boundaries to H2
        # Normalize heading for generic check: strip leading bullets/dashes/symbols
        heading_normalized = re.sub(r'^[\W_]+', '', content.strip()).lower().strip()
        if is_h1 and heading_normalized in GENERIC_HEADINGS:
            item_type = "h2"
            is_h1 = False

        if is_h1:
            if current_items:
                sections.append((current_title, current_items))
            current_title = content.strip()
            current_items = [(item_type, content)]
        else:
            current_items.append((item_type, content))

    if current_items:
        sections.append((current_title, current_items))

    print(f"  Sections: {len(sections)}")

    # Render each section to MD
    written = []
    for i, (title, items) in enumerate(sections):
        lines = []
        prev_type = None

        for item_type, content in items:
            if item_type == "h1":
                lines.append(f"# {content}")
            elif item_type == "h2":
                if prev_type not in ("h1", "h2"):
                    lines.append("")
                lines.append(f"## {content}")
            elif item_type == "image":
                lines.append("")
                lines.append(f"![]({content})")
                lines.append("")
            elif item_type == "table":
                lines.append("")
                lines.append(content)
                lines.append("")
            else:  # body
                if prev_type in ("h1", "h2"):
                    lines.append("")
                lines.append(content)

            prev_type = item_type

        md_content = "\n".join(lines)
        filename = safe_filename(title, i)
        out_path = output_dir / filename
        out_path.write_text(md_content, encoding="utf-8")
        written.append(filename)

    return written


def main():
    if len(sys.argv) < 3:
        print(__doc__)
        sys.exit(1)

    pdf_path = Path(sys.argv[1])
    output_dir = Path(sys.argv[2])

    if not pdf_path.exists():
        print(f"Error: PDF not found: {pdf_path}")
        sys.exit(1)

    print(f"Converting: {pdf_path.name}")
    written = convert_pdf_to_sections(pdf_path, output_dir)
    for f in written:
        size_kb = (output_dir / f).stat().st_size // 1024
        print(f"  {f}  ({size_kb} KB)")
    print(f"Done: {len(written)} section(s)")


if __name__ == "__main__":
    main()
