# -*- coding: utf-8 -*-
"""
render_common.py -- shared engine for the docx/xlsx/pptx exporters.

Philosophy (mirrors SAP zcl_docx + XLSX Workbench):
  - The template is designed once by a human and keeps 100% of the project's
    formatting (fonts, styles, headers/footers, logos, tables, merges, theme).
  - We only FILL data into placeholders; we never regenerate the file.
  - The result is deterministic -- running the same template + JSON on any
    machine or any LLM produces byte-comparable output, because only Python runs.

Placeholder syntax inside a template:
  - Scalar:  {{ field }}   or {{ a.b.c }}   (dot-path into the JSON)
  - Loop:    {{#items}} ... {{/items}}      (repeat a table row or a bullet line)
      * docx/pptx: put both markers in ONE table row, or ONE bullet paragraph.
      * xlsx: put {{#items}} in one cell of the template row; the whole row repeats.
  - Inside a loop, reference the element's fields directly: {{ colA }}, {{ colB }}

on-missing (what to do when a tag has no value in the data):
  error  -> collect every missing tag and raise (default; forces complete data)
  na     -> fill 'N/A'
  blank  -> fill ''
  keep   -> leave {{tag}} untouched so validate.py can flag it
"""
import re
import json

TOKEN = re.compile(r"\{\{\s*([#/]?)\s*([A-Za-z0-9_.\-]+)\s*\}\}")
LOOP_OPEN = re.compile(r"\{\{\s*#\s*([A-Za-z0-9_.\-]+)\s*\}\}")
LOOP_CLOSE = re.compile(r"\{\{\s*/\s*([A-Za-z0-9_.\-]+)\s*\}\}")
# A cell/paragraph whose ENTIRE content is a single scalar tag (no loop marker,
# nothing else around it). Used to preserve native types in Excel.
LONE_SCALAR = re.compile(r"^\s*\{\{\s*([A-Za-z0-9_.\-]+)\s*\}\}\s*$")


class MissingTags(Exception):
    def __init__(self, tags):
        self.tags = sorted(set(tags))
        super().__init__("Missing data for tag(s): " + ", ".join(self.tags))


def resolve(path, context):
    """Read a dot-path 'a.b.c' out of context. Returns (found, value)."""
    cur = context
    for part in path.split("."):
        if isinstance(cur, dict) and part in cur:
            cur = cur[part]
        elif isinstance(cur, list):
            try:
                cur = cur[int(part)]
            except (ValueError, IndexError):
                return False, None
        else:
            return False, None
    return True, cur


def to_text(v):
    if v is None:
        return ""
    if isinstance(v, bool):
        return "true" if v else "false"
    return str(v)


def render_scalar(text, context, on_missing="error", missing_sink=None):
    """Replace every {{path}} in a string (loop markers are left alone)."""
    if "{{" not in text:
        return text

    def repl(m):
        kind, path = m.group(1), m.group(2)
        if kind in ("#", "/"):
            return m.group(0)
        found, val = resolve(path, context)
        if found:
            return to_text(val)
        if on_missing == "na":
            return "N/A"
        if on_missing == "blank":
            return ""
        if on_missing == "keep":
            return m.group(0)
        if missing_sink is not None:
            missing_sink.append(path)
        return ""

    return TOKEN.sub(repl, text)


def render_cell_value(text, context, on_missing="error", missing_sink=None):
    """Like render_scalar, but preserves native JSON types (int/float/bool) when
    the cell holds NOTHING but a single scalar tag, e.g. a cell that is exactly
    "{{ qty }}". This matters for Excel: a numeric value must stay numeric so
    number formats and SUM() keep working. Any mixed content (e.g. "No. {{stt}}")
    falls back to string rendering, since you cannot mix a number with text.
    """
    stripped = strip_loop_markers(text)
    m = LONE_SCALAR.match(stripped)
    if m:
        found, val = resolve(m.group(1), context)
        if found and isinstance(val, (int, float)) and not isinstance(val, bool):
            return val
    return render_scalar(stripped, context, on_missing, missing_sink)


def has_loop_open(text):
    return bool(LOOP_OPEN.search(text or ""))


def loop_name(text):
    m = LOOP_OPEN.search(text or "")
    return m.group(1) if m else None


def strip_loop_markers(text):
    text = LOOP_OPEN.sub("", text or "")
    text = LOOP_CLOSE.sub("", text)
    return text


def child_context(item, parent):
    """Context inside a loop: the element's own fields win, parent is fallback."""
    if isinstance(item, dict):
        merged = dict(parent) if isinstance(parent, dict) else {}
        merged.update(item)
        merged["_item"] = item
        return merged
    base = dict(parent) if isinstance(parent, dict) else {}
    base.update({"_item": item, "value": item})
    return base


def get_list(name, context):
    found, val = resolve(name, context)
    if not found or val is None:
        return []
    if isinstance(val, list):
        return val
    return [val]


def load_data(path):
    with open(path, "r", encoding="utf-8") as f:
        return json.load(f)
