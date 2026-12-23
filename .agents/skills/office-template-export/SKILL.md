---
name: office-template-export
description: >-
  Fill Word (.docx), Excel (.xlsx), and PowerPoint (.pptx) documents from an
  existing PROJECT TEMPLATE using {{tag}} placeholders and {{#items}}...{{/items}}
  loops, keeping 100% of the formatting (fonts, styles, headers/footers, logos,
  tables, merges, formulas, theme). Input is a single JSON file; the result is
  deterministic (no LLM free-generation). Use this whenever the user wants to
  produce meeting minutes / MOM, proposals, status reports, technical specification (TS), functional specification or Excel forms from a company-standard template, or says "fill the template",
  "export by template", "điền vào template", "xuất theo mẫu", "fill template",
  "export docx/excel/pptx theo template". Optionally pull the input data from
  email/SharePoint via MCP, but ALWAYS confirm scope first.
---

# Office Template Export — fill data into docx/xlsx/pptx templates

## 1. Why this skill exists

Letting an LLM "just generate a Word/Excel file" gives **unstable** results across
models (Claude, Codex, …) and easily breaks a company's standard template. This
skill follows the philosophy of SAP **zcl_docx** (Word Content Controls) and
**XLSX Workbench** (binding cell regions):

> **A human designs the template once → we only FILL data into placeholders →
> we never regenerate the file.** Formatting is preserved 100% and the result is
> deterministic: the same template + JSON produces the same output on any machine
> or any LLM, because only Python runs.

## 2. When to use

- Produce meeting minutes / MOM, proposals, status reports, technical specification (TS), functional specification … from a **standard template**.
- Fill Excel forms while keeping format, formulas, and merges intact.
- Repeat **table rows** (many data lines) or **bullet lines** (attendee lists, etc.).
- Separate the **data (JSON)** from the **presentation (template)**.

## 3. Prepare the template (once per document type)

Open the project template in Word/Excel/PowerPoint and type placeholders exactly
where the value should appear:

| Kind | Syntax in the template |
|---|---|
| Scalar value | `{{ field_name }}` or dot-path `{{ meeting.location }}` |
| Table row loop | Put `{{#rows}}` in the first cell of the **template row**; other cells use `{{ col }}` |
| Bullet/paragraph loop | One paragraph: `{{#attendees}}{{ name }} – {{ role }}{{/attendees}}` |
| Excel row loop | Put `{{#items}}` in the first cell of the template row; the whole row is cloned |

Details and format-preserving tips: see `reference/template_authoring.md`.

## 4. Prepare the data (JSON)

One `.json` file whose keys match the tags. Arrays drive the loops. Runnable
examples live in `examples/` (see section 8). Minimal shape:

```json
{
  "title": "Meeting Minutes",
  "date": "13/07/2026",
  "attendees": [
    {"name": "Mr A", "role": "Chair"},
    {"name": "Ms B", "role": "Secretary"}
  ],
  "rows": [
    {"stt": "1", "noidung": "Confirm the schedule", "han": "20/07"}
  ]
}
```

Type note: a cell/paragraph that is **only** a numeric tag (e.g. an Excel cell
holding exactly `{{ qty }}`) keeps its native number, so number formats and
`SUM()` keep working. Mixed content like `No. {{stt}}` is always rendered as text.

## 5. Run (standard workflow)

```bash
# dispatcher picks the engine from the template extension, then validates
python scripts/export.py \
    --template "TEMPLATE.docx" \
    --data     "data.json" \
    --out      "RESULT.docx" \
    --on-missing error \
    --validate
```

- `--on-missing`:
  - `error` (default) → if a tag has no data, STOP and list the missing tags (safest; forces complete data).
  - `na` → fill `N/A`; `blank` → leave empty; `keep` → keep `{{tag}}` so validate catches it.
- `--validate` → after filling, scan the output for any leftover `{{...}}`.

Run a single engine directly: `export_docx.py`, `export_xlsx.py`, `export_pptx.py`
(same arguments). Check any file: `python scripts/validate.py RESULT.docx`.

**Always** finish by running `validate.py`, and render a PDF to eyeball the layout
if LibreOffice is available.

## 5b. Word content controls: drop-downs & check boxes

Some Word templates use **content controls** (SDT) instead of text — a drop-down
list ("Loại phát triển") or a matrix of check boxes ("Loại ứng dụng"). `{{tag}}`
placeholders CANNOT drive these: a control carries its own widget state, not text.
Use `scripts/export_docx_controls.py`, which edits the control node directly and
matches each control by its **adjacent label** (no tagging of the template needed).

```bash
# 1) read every control (drop-down options + checkbox labels come FROM the template)
python scripts/export_docx_controls.py list TEMPLATE.docx
# 2) apply the chosen values
python scripts/export_docx_controls.py set IN.docx OUT.docx answers.json
```

`answers.json`:
```json
{
  "dropdowns": {"(dropdown)": "Tùy chỉnh chức năng (E2: Phát triển chức năng mới)"},
  "checkboxes": ["Transactional Apps", "SAP Fiori Elements", "Worklist"]
}
```
The drop-down value must be one of that control's own options (engine validates).
Every checkbox whose label is listed is **ticked**, the rest are **cleared**.

**Interactive flow (when a user invokes the skill):** run `list` first, then ASK
the user for the values that aren't obvious — the drop-down options and checkbox
labels are read straight from the template, so the question always offers the
valid choices. Because `AskUserQuestion` shows at most 4 options, present a long
checkbox matrix in logical groups (Transactional → Fiori / Fiori Elements /
Classic; then Analytical; Fact Sheet), or just list the labels as numbered text
and let the user reply which to tick. Never invent a value — only set what the
user answered. Then run `set`, and finish with `update_toc.py` (§7) for a clean file.

## 6. Pull data from email / SharePoint via MCP (optional — must confirm)

This skill does **not** read email/SharePoint on its own. If the user wants to fill
a template from an MCP source (Outlook, SharePoint…), follow
`reference/mcp_integration.md`:

1. **Ask and wait for confirmation** of the access scope (which mailbox, which folder, which date range).
2. Read **only** (read-only) — never send, edit, or delete anything.
3. Export the data to an **intermediate JSON** for the user to review first.
4. Then run `export.py` with that JSON.

## 7. Known limits

- Keep a placeholder inside a single, **uniformly formatted** run/cell (don't bold
  part of a paragraph that also contains a tag) — the engine collapses runs to the
  first run to preserve format.
- Excel: formulas/charts/images are kept as long as you don't fill over them.
  `insert_rows` shifts cells down but does **not** rewrite formula ranges, so keep
  totals outside the loop area and size their range for the final row count.
- PPTX v1: scalars + table row loops. Duplicating whole slides per array is v2.
- Word **Table of Contents / fields** show a *cached* result. python-docx cannot
  paginate, so it can't recompute page numbers itself. By default `export_docx`
  flags the document (`<w:updateFields>` in settings + marks the TOC field dirty),
  so **Word refreshes the TOC when the file is opened** (you may see an "Update
  fields?" prompt — that's expected). Pass `--no-update-toc` to disable. To bake
  the numbers in **headless** (no human opening Word), run
  `python scripts/update_toc.py OUT.docx` — it drives Microsoft Word via COM
  (Windows + Word + `pip install pywin32`). Close interactive Word windows first;
  never `taskkill /IM WINWORD.EXE` to clean up (it closes the user's open docs).
- Needs Python 3 + `python-docx`, `openpyxl`, `python-pptx` (`pip install`).

## 8. Test fixtures (verify the skill end-to-end)

`examples/make_fixtures.py` regenerates three self-contained templates, each paired
with a `data.json`, exercising every code path:

| Folder | Template | Exercises |
|---|---|---|
| `examples/meeting_minutes/` | `template.docx` | scalar, bullet loop, table row loop, footer scalar |
| `examples/equipment_register/` | `template.xlsx` | scalar, row loop, native-number cells, preserved formula |
| `examples/project_status/` | `template.pptx` | scalar text box, table row loop |

Smoke-test after any change to the scripts:

```bash
python examples/make_fixtures.py            # (re)build the templates
python scripts/export.py --template examples/meeting_minutes/template.docx \
    --data examples/meeting_minutes/data.json --out /tmp/mm.docx --validate
python scripts/export.py --template examples/equipment_register/template.xlsx \
    --data examples/equipment_register/data.json --out /tmp/er.xlsx --validate
python scripts/export.py --template examples/project_status/template.pptx \
    --data examples/project_status/data.json --out /tmp/ps.pptx --validate
```

All three should print `OK ->` and `[validate] clean`.

## 9. Skill layout

```
office-template-export/
  SKILL.md
  scripts/    export.py  export_docx.py  export_xlsx.py  export_pptx.py
              export_docx_controls.py   (drop-down / check-box content controls)
              update_toc.py             (headless TOC/field refresh via Word COM)
              render_common.py  validate.py
  reference/  template_authoring.md   mcp_integration.md
  examples/   make_fixtures.py
              meeting_minutes/{template.docx, data.json}
              equipment_register/{template.xlsx, data.json}
              project_status/{template.pptx, data.json}
```
