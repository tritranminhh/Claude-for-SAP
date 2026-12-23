# -*- coding: utf-8 -*-
"""
export.py -- dispatcher: pick the engine from the template's extension.

    python export.py --template T.(docx|xlsx|pptx) --data DATA.json --out OUT.ext
                     [--on-missing error|na|blank|keep] [--validate]

--validate: after filling, scan the output for leftover placeholders (recommended).
"""
import argparse
import sys
import os

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import render_common as rc


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--template", required=True)
    ap.add_argument("--data", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--on-missing", default="error", choices=["error", "na", "blank", "keep"])
    ap.add_argument("--validate", action="store_true")
    ap.add_argument("--no-update-toc", dest="update_toc", action="store_false", default=True,
                    help="docx only: do not flag the Table of Contents for refresh on open")
    a = ap.parse_args()

    ext = os.path.splitext(a.template)[1].lower()
    data = rc.load_data(a.data)

    if ext == ".docx":
        import export_docx as eng
    elif ext == ".xlsx":
        import export_xlsx as eng
    elif ext == ".pptx":
        import export_pptx as eng
    else:
        print("Unsupported extension: " + ext, file=sys.stderr)
        sys.exit(2)

    kwargs = {"update_toc": a.update_toc} if ext == ".docx" else {}
    try:
        eng.fill(a.template, data, a.out, a.on_missing, **kwargs)
    except rc.MissingTags as e:
        print("ERROR: " + str(e), file=sys.stderr)
        sys.exit(2)
    print("OK ->", a.out)

    if a.validate:
        import validate as v
        leftovers = v.scan_zip_xml(a.out)
        if leftovers:
            print("WARNING: leftover placeholders: " + ", ".join(sorted(leftovers)))
            sys.exit(1)
        print("[validate] clean - no placeholders left.")


if __name__ == "__main__":
    main()
