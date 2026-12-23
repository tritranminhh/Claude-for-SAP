# -*- coding: utf-8 -*-
"""
export_docx_controls.py -- fill Word CONTENT CONTROLS (SDT) that {{tag}} text
placeholders cannot touch: drop-down lists and check boxes.

Placeholders replace text; content controls carry their own widget state, so
they need node-level edits. Controls are matched by their **adjacent label**
(the text sitting next to the control) -- no tagging of the template required.

Two modes:

  list   -- dump every control as JSON so the caller can ask the user:
            python export_docx_controls.py list TEMPLATE.docx
            -> {"dropdowns": [{"label","current","options"}],
                "checkboxes":[{"label","checked"}]}

  set    -- apply answers and write the result:
            python export_docx_controls.py set TEMPLATE.docx OUT.docx ANSWERS.json
            ANSWERS.json = {"dropdowns": {"Loại phát triển":"Tùy chỉnh chức năng (E2...)"},
                            "checkboxes":["SAP Fiori Elements","Worklist"]}
            -> dropdown set to the chosen item (must be one of its options);
               every checkbox whose label is listed is TICKED, the rest CLEARED.

Deterministic: it only sets what the answers say; it never invents a value.
Format is preserved -- we edit the control's state + glyph, nothing else.
"""
import json
import sys

from docx import Document
from docx.oxml.ns import qn

W = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"
W14 = "http://schemas.microsoft.com/office/word/2010/wordml"
CHECKED_CHAR = "☒"     # ☒
UNCHECKED_CHAR = "☐"   # ☐


def w(tag):
    return "{%s}%s" % (W, tag)


def w14(tag):
    return "{%s}%s" % (W14, tag)


def iter_sdts(doc):
    """Every SDT in the document body, in reading order (tables included)."""
    return doc.element.body.findall(".//" + w("sdt"))


def sdt_kind(pr):
    if pr is None:
        return "text"
    if pr.find(w("dropDownList")) is not None:
        return "dropDown"
    if pr.find(w("comboBox")) is not None:
        return "comboBox"
    if pr.find(w14("checkbox")) is not None:
        return "checkbox"
    return "text"


def sdt_content_text(sdt):
    content = sdt.find(w("sdtContent"))
    if content is None:
        return ""
    return "".join(t.text or "" for t in content.iter(w("t")))


def sdt_label(sdt):
    """Label = the paragraph text around the control, minus the checkbox glyph.

    A checkbox SDT is inline in a paragraph whose remaining runs hold the label
    ('Worklist', 'List Report', ...). For a dropdown we fall back to the nearest
    table-row header cell, else the enclosing paragraph text.
    """
    p = sdt.getparent()
    while p is not None and p.tag != w("p"):
        p = p.getparent()
    if p is None:
        return ""
    text = "".join(t.text or "" for t in p.iter(w("t")))
    for g in (CHECKED_CHAR, UNCHECKED_CHAR):
        text = text.replace(g, "")
    return text.strip()


def dropdown_options(pr):
    dl = pr.find(w("dropDownList"))
    if dl is None:
        dl = pr.find(w("comboBox"))
    opts = []
    for li in dl.findall(w("listItem")):
        dt = li.get(w("displayText"))
        if dt:                       # skip the empty "Choose an item." entry
            opts.append(dt)
    return opts


def list_controls(path):
    doc = Document(path)
    drops, checks = [], []
    for sdt in iter_sdts(doc):
        pr = sdt.find(w("sdtPr"))
        kind = sdt_kind(pr)
        if kind in ("dropDown", "comboBox"):
            drops.append({"label": sdt_label(sdt) or "(dropdown)",
                          "current": sdt_content_text(sdt).strip(),
                          "options": dropdown_options(pr)})
        elif kind == "checkbox":
            cb = pr.find(w14("checkbox"))
            ch = cb.find(w14("checked"))
            checks.append({"label": sdt_label(sdt),
                           "checked": (ch is not None and ch.get(w14("val")) in ("1", "true"))})
    return {"dropdowns": drops, "checkboxes": checks}


def set_dropdown(sdt, value):
    content = sdt.find(w("sdtContent"))
    runs = content.findall(".//" + w("r"))
    if not runs:
        return
    # write value into the first run's w:t, blank the rest (keep formatting)
    first = runs[0]
    for t in first.findall(w("t")):
        first.remove(t)
    t = first.makeelement(w("t"), {})
    t.set(qn("xml:space"), "preserve")
    t.text = value
    first.append(t)
    for r in runs[1:]:
        for t in r.findall(w("t")):
            t.text = ""


def set_checkbox(sdt, checked):
    pr = sdt.find(w("sdtPr"))
    cb = pr.find(w14("checkbox"))
    ch = cb.find(w14("checked"))
    if ch is None:
        ch = cb.makeelement(w14("checked"), {})
        cb.insert(0, ch)
    ch.set(w14("val"), "1" if checked else "0")
    # update the visible glyph in sdtContent
    content = sdt.find(w("sdtContent"))
    glyph = CHECKED_CHAR if checked else UNCHECKED_CHAR
    tnodes = content.findall(".//" + w("t"))
    if tnodes:
        tnodes[0].text = glyph
        for extra in tnodes[1:]:
            extra.text = ""


def apply_answers(path, out, answers):
    doc = Document(path)
    want_drop = {k.strip().lower(): v for k, v in answers.get("dropdowns", {}).items()}
    want_checked = {s.strip().lower() for s in answers.get("checkboxes", [])}
    problems = []

    for sdt in iter_sdts(doc):
        pr = sdt.find(w("sdtPr"))
        kind = sdt_kind(pr)
        label = sdt_label(sdt)
        key = label.strip().lower()
        if kind in ("dropDown", "comboBox"):
            # a document usually has one such control; match by label or take any pending
            val = want_drop.get(key)
            if val is None and len(want_drop) == 1 and key in ("", "(dropdown)"):
                val = next(iter(want_drop.values()))
            if val is not None:
                if val not in dropdown_options(pr):
                    problems.append("dropdown value not in options: " + val)
                else:
                    set_dropdown(sdt, val)
        elif kind == "checkbox":
            set_checkbox(sdt, key in want_checked)

    if problems:
        raise ValueError("; ".join(problems))
    doc.save(out)
    return out


def main(argv):
    if len(argv) >= 2 and argv[0] == "list":
        print(json.dumps(list_controls(argv[1]), ensure_ascii=False, indent=2))
        return 0
    if len(argv) >= 4 and argv[0] == "set":
        with open(argv[3], "r", encoding="utf-8") as f:
            answers = json.load(f)
        apply_answers(argv[1], argv[2], answers)
        print("OK ->", argv[2])
        return 0
    print(__doc__)
    return 2


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
