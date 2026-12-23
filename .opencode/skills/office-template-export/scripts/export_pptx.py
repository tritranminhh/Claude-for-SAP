# -*- coding: utf-8 -*-
"""
export_pptx.py -- fill JSON data into a PowerPoint template (.pptx), keeping
layout and theme.

    python export_pptx.py --template TEMPLATE.pptx --data DATA.json --out OUT.pptx
                          [--on-missing error|na|blank|keep]

Supports:
  - Scalar {{field}} in a text box / shape / table cell.
  - Table row loop: a row whose cell holds {{#items}} => the row is cloned per element.
  (Duplicating whole slides per array element is planned for v2.)
"""
import argparse
import copy
import sys
import os

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import render_common as rc

from pptx import Presentation
from pptx.oxml.ns import qn

A_T = qn("a:t")
A_TR = qn("a:tr")


def para_text(p):
    return "".join(r.text or "" for r in p.runs)


def set_para_text(p, new_text):
    runs = p.runs
    if not runs:
        r = p.add_run()
        r.text = new_text
        return
    runs[0].text = new_text
    for r in runs[1:]:
        r._r.getparent().remove(r._r)


def render_text_frame(tf, ctx, on_missing, sink):
    for p in tf.paragraphs:
        full = para_text(p)
        if "{{" in full:
            new = rc.render_scalar(rc.strip_loop_markers(full), ctx, on_missing, sink)
            set_para_text(p, new)


def render_tr_texts(tr, ctx, on_missing, sink):
    for t in tr.iter(A_T):
        if t.text and "{{" in t.text:
            t.text = rc.render_scalar(rc.strip_loop_markers(t.text), ctx, on_missing, sink)


def render_table(tbl_shape, ctx, on_missing, sink):
    table = tbl_shape.table
    tbl_el = table._tbl
    for tr in list(tbl_el.iterfind(A_TR)):
        row_text = "".join(tr.itertext())
        if rc.has_loop_open(row_text):
            name = rc.loop_name(row_text)
            items = rc.get_list(name, ctx)
            idx = list(tbl_el).index(tr)
            for i, item in enumerate(items):
                new_tr = copy.deepcopy(tr)
                tbl_el.insert(idx + i, new_tr)
                render_tr_texts(new_tr, rc.child_context(item, ctx), on_missing, sink)
            tbl_el.remove(tr)
    for row in table.rows:
        for cell in row.cells:
            render_text_frame(cell.text_frame, ctx, on_missing, sink)


def process_shapes(shapes, ctx, on_missing, sink):
    for shape in shapes:
        if shape.has_text_frame:
            render_text_frame(shape.text_frame, ctx, on_missing, sink)
        if shape.has_table:
            render_table(shape, ctx, on_missing, sink)
        try:
            if shape.shape_type == 6:  # group
                process_shapes(shape.shapes, ctx, on_missing, sink)
        except Exception:
            pass


def fill(template, data, out, on_missing="error"):
    prs = Presentation(template)
    sink = [] if on_missing == "error" else None
    for slide in prs.slides:
        process_shapes(slide.shapes, data, on_missing, sink)
    if on_missing == "error" and sink:
        raise rc.MissingTags(sink)
    prs.save(out)
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--template", required=True)
    ap.add_argument("--data", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--on-missing", default="error", choices=["error", "na", "blank", "keep"])
    a = ap.parse_args()
    data = rc.load_data(a.data)
    try:
        fill(a.template, data, a.out, a.on_missing)
    except rc.MissingTags as e:
        print("ERROR: " + str(e), file=sys.stderr)
        sys.exit(2)
    print("OK ->", a.out)


if __name__ == "__main__":
    main()
