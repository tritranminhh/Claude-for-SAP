# -*- coding: utf-8 -*-
"""
export_xlsx.py -- fill JSON data into an Excel template (.xlsx), keeping
formatting, formulas, and merges.

Usage:
    python export_xlsx.py --template TEMPLATE.xlsx --data DATA.json --out OUT.xlsx
                          [--on-missing error|na|blank|keep]

Supports:
  - Scalar {{field}} in a cell -> replaces the text while keeping the cell's
    style and number format. A cell that is ONLY a numeric tag keeps its native
    number type, so number formats and SUM() keep working.
  - Row loop: one cell of the template row holds {{#items}} => the whole row is
    the template and is cloned downward for each element (per-cell style and row
    height preserved).
  - Every sheet is processed. Formulas/charts/images you do not touch are kept.

Note (XLSX Workbench "Loopstep" spirit): the template row defines the format
once; data is injected and the row self-replicates. The rest of the template
stays exactly as designed. Formula ranges do NOT auto-widen across inserted
rows (openpyxl shifts cells but does not rewrite references) -- keep totals
outside the loop area and size them for the final row count.
"""
import argparse
import copy
import sys
import os

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import render_common as rc

import openpyxl
from openpyxl.utils import get_column_letter


def cell_text(c):
    return c.value if isinstance(c.value, str) else None


def render_row_cells(ws, row_idx, ctx, on_missing, sink):
    for c in ws[row_idx]:
        t = cell_text(c)
        if t and "{{" in t:
            c.value = rc.render_cell_value(t, ctx, on_missing, sink)


def clone_row_style(ws, src_idx, dst_idx):
    """Copy style + row height from row src to row dst (which must exist)."""
    src_dim = ws.row_dimensions.get(src_idx)
    if src_dim is not None and src_dim.height is not None:
        ws.row_dimensions[dst_idx].height = src_dim.height
    for c in ws[src_idx]:
        d = ws.cell(row=dst_idx, column=c.column)
        if c.has_style:
            d._style = copy.copy(c._style)


def process_sheet(ws, data, on_missing, sink):
    # Scan top-down; process sequentially because inserting rows shifts indexes.
    r = 1
    max_guard = 100000
    while r <= ws.max_row and max_guard > 0:
        max_guard -= 1
        row_text = " ".join((cell_text(c) or "") for c in ws[r])
        if rc.has_loop_open(row_text):
            name = rc.loop_name(row_text)
            items = rc.get_list(name, data)
            # Row r is the template; insert len(items) rows, reusing row r as the first.
            n = len(items)
            if n == 0:
                ws.delete_rows(r, 1)
                continue
            if n > 1:
                ws.insert_rows(r + 1, n - 1)
                for k in range(1, n):
                    clone_row_style(ws, r, r + k)
                    # copy the template text (placeholders) into the new row
                    for c in ws[r]:
                        ws.cell(row=r + k, column=c.column).value = c.value
            for k, item in enumerate(items):
                citx = rc.child_context(item, data)
                render_row_cells(ws, r + k, citx, on_missing, sink)
            r += n
            continue
        # ordinary row: scalar fill
        render_row_cells(ws, r, data, on_missing, sink)
        r += 1


def fill(template, data, out, on_missing="error"):
    wb = openpyxl.load_workbook(template)  # keep formulas (not data_only)
    sink = [] if on_missing == "error" else None
    for ws in wb.worksheets:
        process_sheet(ws, data, on_missing, sink)
    if on_missing == "error" and sink:
        raise rc.MissingTags(sink)
    wb.save(out)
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
