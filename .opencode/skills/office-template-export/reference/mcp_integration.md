# Pulling template data from Email / SharePoint via MCP

By default this skill takes its data from a **JSON file**. This (optional) section
explains how to pull data from an MCP source and turn it into that JSON.
**You must ask and wait for the user's confirmation before reading anything.**

## Mandatory rules

1. **Confirm scope first.** Ask exactly: which source (Outlook/SharePoint), which
   mailbox/folder, which date range, which keywords. Access only after the user agrees.
2. **Read-only.** Never send, reply, edit, delete, or move anything.
3. **Intermediate JSON.** Always write the extracted data to a `.json` for the user
   to review, then run `export.py`.
4. **Don't store sensitive information** beyond what the task needs.

## Common MCP tools (when connected)

- **Outlook / Microsoft 365**: `outlook_email_search` (filter by `subject`, `sender`,
  `afterDateTime`/`beforeDateTime`), `read_resource` (read mail/attachment content),
  `sharepoint_folder_search` / `sharepoint_search` (list/read files in the project folder).
- **Calendar**: `outlook_calendar_search` to confirm a meeting (time, room, cancelled or not).

## Suggested flow

```
1) Ask to confirm scope  ->  (wait for approval)
2) Call MCP read-only, extract the needed fields
3) Write data.json (matching the template's tag names)
4) python scripts/export.py --template TEMPLATE.docx --data data.json --out OUT.docx --validate
5) Render PDF + validate, and flag any inferred values for the user to review
```

## Example mapping (a report email → JSON)

```json
{
  "title": "Progress report 13/07/2026",
  "issue_date": "14/07/2026",
  "location": "N/A (reported by email)",
  "attendees": [{"name": "…", "role": "…"}],
  "rows": [{"stt": "1.1", "noidung": "…", "han": "N/A"}]
}
```

> If a field has no reliable source, use `N/A` and tell the user to fill it in.
> Do NOT invent numbers.
