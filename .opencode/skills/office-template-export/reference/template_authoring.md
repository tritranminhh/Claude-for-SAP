# Adding placeholders to a template (docx / xlsx / pptx)

Goal: put tags into the **project's real standard template** so the engine only
fills data and keeps 100% of the format. Do it once, reuse forever.

## General rules

- Scalar placeholder: `{{ field_name }}`. Use a dot-path for nested data: `{{ meeting.location }}`.
- Field names: letters/digits/`_`/`.`/`-`. No spaces inside a name.
- Put the tag exactly where the text should be replaced. **Type it in one go**
  (`{{name}}`) — don't let Word split `{{`, `name`, `}}` into differently formatted
  runs (that breaks the tag). Tip: type the tag in Notepad and paste it, or select
  the whole tag afterward and reset it to one font.
- A paragraph/cell that contains a tag should be **uniformly formatted** (don't
  bold half of a paragraph that also holds a tag).

## Word (.docx)

### Scalar
Type directly in a paragraph, table cell, header, or footer:
```
Issued on: {{ issue_date }}
Title: {{ title }}
```

### Table row loop
In a table, create **one template row**. Put `{{#name_of_array}}` in the first cell
(next to its field); the remaining cells are just fields:

| No. | Item | Due |
|---|---|---|
| `{{#tasks}}{{stt}}` | `{{noidung}}` | `{{han}}` |

The engine clones the template row for each element of `tasks`, keeping
border/shading/column widths intact.

### Bullet / repeating list
Make one template bullet line (keep the template's bullet style) and put both
markers in a single paragraph:
```
{{#attendees}}{{name}} – {{role}}{{/attendees}}
```
Each element of `attendees` becomes one bullet.

## Excel (.xlsx)

### Scalar
Type `{{field}}` into the target cell. The cell keeps its number format, font,
color, and borders. If a cell holds **only** a numeric tag (exactly `{{ qty }}`),
the value stays a native number so number formats and `SUM()` keep working.

### Row loop
Template row: put `{{#name_of_array}}` in the first cell, fields in the rest:

```
A5: {{#rows}}{{stt}}   B5: {{noidung}}   C5: {{han}}
```
The engine inserts rows below and copies the template row's style. Formulas
elsewhere are preserved.

> Trap: `insert_rows` shifts cells down but does **not** rewrite formula ranges.
> A `=SUM(D5:D5)` placed just under a 1-row loop template stays `=SUM(D5:D5)`
> even after the loop expands to D5:D8. Keep totals outside the loop area and size
> their range for the final row count (e.g. leave enough rows, or compute the
> total in the JSON and fill it as a scalar).

## PowerPoint (.pptx)

### Scalar
Type `{{field}}` in a text box or table cell of a slide. Theme/position/size are kept.

### Table row loop in a slide
Same as Word: the template row has `{{#name_of_array}}` in its first cell; the
other cells are fields.

## Check after filling

- `python scripts/validate.py OUT.ext` → no `{{...}}` left means success.
- Render a PDF (LibreOffice) and compare against the template to confirm the layout is unchanged.
