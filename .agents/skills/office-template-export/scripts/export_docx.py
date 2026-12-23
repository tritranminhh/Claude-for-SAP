# -*- coding: utf-8 -*-
"""
export_docx.py -- fill JSON data into a Word template (.docx), keeping 100% format.

Usage:
    python export_docx.py --template TEMPLATE.docx --data DATA.json --out OUT.docx
                          [--on-missing error|na|blank|keep]

Supports:
  - Scalar {{field}} / {{a.b}} in body, tables, header, footer.
  - Table row loop: a row whose cell holds {{#items}} => that row is the template,
    cloned for each element of items.
  - Bullet/paragraph loop: one paragraph holding {{#items}}...{{/items}} => the
    paragraph is duplicated per element (bullet/numbering style preserved).

How format is preserved: work only on a copy of the template, replace text in the
paragraph's first run (keeping its w:rPr), and clone w:tr / w:p nodes via deepcopy.
A paragraph that mixes formats around a tag collapses to the first run's format,
so keep each tag inside a single, uniformly formatted run.
"""
import argparse
import copy
import sys
import os

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import render_common as rc

from docx import Document
from docx.oxml import OxmlElement
from docx.oxml.ns import qn


def mark_toc_for_update(doc):
    """Ask Word to refresh every field (incl. the Table of Contents) when the
    file is opened, and mark the TOC field 'dirty' so it recomputes for sure.

    We do NOT compute page numbers here: python-docx cannot paginate, so the
    actual TOC is rebuilt by Word on open. Zero extra dependency, format intact.
    """
    # 1) global flag in settings.xml -> Word updates fields on open
    settings = doc.settings.element
    if settings.find(qn("w:updateFields")) is None:
        upd = OxmlElement("w:updateFields")
        upd.set(qn("w:val"), "true")
        settings.insert(0, upd)
    # 2) mark each TOC field's fldChar begin as dirty (belt-and-suspenders)
    body = doc.element.body
    for instr in body.iter(qn("w:instrText")):
        if instr.text and "TOC" in instr.text:
            run = instr.getparent()          # <w:r> holding this instrText
            begin = run.getprevious()         # usually the <w:r> with fldChar begin
            if begin is not None:
                fld = begin.find(qn("w:fldChar"))
                if fld is not None and fld.get(qn("w:fldCharType")) == "begin":
                    fld.set(qn("w:dirty"), "true")


def set_paragraph_text(paragraph, new_text):
    """Set new text on a paragraph, keep the first run's format, drop extra runs."""
    p = paragraph._p
    runs = p.findall(qn("w:r"))
    if not runs:
        r = p.makeelement(qn("w:r"), {})
        p.append(r)
        runs = [r]
    first = runs[0]
    for r in runs[1:]:
        p.remove(r)
    for ch in list(first):
        if ch.tag != qn("w:rPr"):
            first.remove(ch)
    # A value may legitimately contain line breaks (multi-line spec text). Word does not
    # render "\n" inside w:t, so emit one w:t per line separated by w:br. This keeps the
    # paragraph -- and therefore its style -- untouched.
    lines = new_text.split("\n")
    for idx, line in enumerate(lines):
        if idx:
            first.append(first.makeelement(qn("w:br"), {}))
        t = first.makeelement(qn("w:t"), {})
        t.set(qn("xml:space"), "preserve")
        t.text = line
        first.append(t)


def para_full_text(paragraph):
    return "".join(r.text or "" for r in paragraph.runs)


def render_paragraph_scalar(paragraph, ctx, on_missing, sink):
    full = para_full_text(paragraph)
    if "{{" not in full:
        return
    new = rc.render_scalar(rc.strip_loop_markers(full), ctx, on_missing, sink)
    set_paragraph_text(paragraph, new)


def expand_paragraph_loops(container, ctx, on_missing, sink):
    """Duplicate bullet-loop paragraphs ({{#x}}...{{/x}} within the same p)."""
    # container: exposes .paragraphs and ._element (body/cell)
    paras = list(container.paragraphs)
    for para in paras:
        full = para_full_text(para)
        if not rc.has_loop_open(full):
            continue
        name = rc.loop_name(full)
        # only handle here if the closing marker is in the same paragraph (bullet-loop)
        if not rc.LOOP_CLOSE.search(full):
            continue
        items = rc.get_list(name, ctx)
        p_el = para._p
        parent = p_el.getparent()
        idx = list(parent).index(p_el)
        for i, item in enumerate(items):
            newp = copy.deepcopy(p_el)
            parent.insert(idx + i, newp)
            # render newp
            from docx.text.paragraph import Paragraph
            np = Paragraph(newp, para._parent)
            citx = rc.child_context(item, ctx)
            txt = rc.render_scalar(rc.strip_loop_markers(para_full_text(np)), citx, on_missing, sink)
            set_paragraph_text(np, txt)
        parent.remove(p_el)


def expand_table_row_loops(table, ctx, on_missing, sink):
    """Clone a table row whose cell holds {{#items}}."""
    tbl = table._tbl
    for row in list(table.rows):
        row_text = " ".join(c.text for c in row.cells)
        if not rc.has_loop_open(row_text):
            continue
        name = rc.loop_name(row_text)
        items = rc.get_list(name, ctx)
        tr = row._tr
        idx = list(tbl).index(tr)
        for i, item in enumerate(items):
            new_tr = copy.deepcopy(tr)
            tbl.insert(idx + i, new_tr)
            from docx.table import _Row
            nr = _Row(new_tr, table)
            citx = rc.child_context(item, ctx)
            for cell in nr.cells:
                for para in cell.paragraphs:
                    ft = para_full_text(para)
                    if "{{" in ft:
                        txt = rc.render_scalar(rc.strip_loop_markers(ft), citx, on_missing, sink)
                        set_paragraph_text(para, txt)
        tbl.remove(tr)


def process_container(container, ctx, on_missing, sink):
    # 1) bullet-loop paragraphs
    expand_paragraph_loops(container, ctx, on_missing, sink)
    # 2) scalar fill for paragraphs
    for para in container.paragraphs:
        render_paragraph_scalar(para, ctx, on_missing, sink)
    # 3) tables
    for table in container.tables:
        expand_table_row_loops(table, ctx, on_missing, sink)
        for row in table.rows:
            for cell in row.cells:
                process_container(cell, ctx, on_missing, sink)


def fill(template, data, out, on_missing="error", update_toc=True):
    doc = Document(template)
    sink = [] if on_missing == "error" else None

    # document body
    process_container(doc, data, on_missing, sink)
    # headers/footers
    for section in doc.sections:
        for hf in (section.header, section.footer,
                   section.first_page_header, section.first_page_footer,
                   section.even_page_header, section.even_page_footer):
            try:
                process_container(hf, data, on_missing, sink)
            except Exception:
                pass

    if on_missing == "error" and sink:
        raise rc.MissingTags(sink)

    if update_toc:
        mark_toc_for_update(doc)

    doc.save(out)
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--template", required=True)
    ap.add_argument("--data", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--on-missing", default="error", choices=["error", "na", "blank", "keep"])
    ap.add_argument("--no-update-toc", dest="update_toc", action="store_false", default=True,
                    help="Do not flag the Table of Contents for refresh on open in Word")
    a = ap.parse_args()
    data = rc.load_data(a.data)
    try:
        fill(a.template, data, a.out, a.on_missing, a.update_toc)
    except rc.MissingTags as e:
        print("ERROR: " + str(e), file=sys.stderr)
        sys.exit(2)
    print("OK ->", a.out)


if __name__ == "__main__":
    main()
