---
name: abap-backend-register
description: Register a Fiori app's full ABAP backend stack in the fiori-backends registry. Use when user wants to "add backend", "register Fiori app", "add app to registry", "thêm backend", "đăng ký Fiori app", or provides an app's architecture chain (Service Binding → Behavior Definition → Implementation Classes).
---

# ABAP Backend Register

Creates a per-app detail file in `src/abap/shared/fiori-backends/` and adds a row to `INDEX.md`.

```
src/abap/shared/fiori-backends/
├── INDEX.md          ← quick lookup table
└── F<ID>_<APP>.md    ← one file per Fiori app
```

---

## Step 1 — Collect info

Extract from the user's message or ask for:

| Field                 | Required | Example                           |
| --------------------- | -------- | --------------------------------- |
| `app_name`            | Yes      | `Manage Isolation Certificates`   |
| `bsp_app_id`          | Yes      | `EAM_IC_MANS1`                    |
| `fiori_id`            | Yes      | `F8504`                           |
| `package`             | Yes      | `ASM_ISLTNCERT_RAP`               |
| `service_binding`     | Yes      | `UI_ISLINCERT_MANAGE`             |
| `service_definition`  | Yes      | `ISOLATIONCERTIFICATE (v0001)`    |
| `behavior_definition` | Yes      | `R_ISOLATIONCERTIFICATETP`        |
| `classes`             | Yes      | List of `[NODE] CLASS_NAME` pairs |
| `notes`               | No       | Debugging tips, entry points      |

If the user's message already contains all required fields, skip asking and go to Step 2.

## Step 2 — Generate the detail file

**File path**: `src/abap/shared/fiori-backends/F<fiori_id>_<bsp_app_id_sanitized>.md`

Sanitize `bsp_app_id` for filename: uppercase, spaces → `_`, strip special chars.
Example: `ZMM APP S1` → `ZMM_APP_S1`

**File structure**:

1. Header table: BSP App ID, Fiori ID, Package
2. `---` divider
3. Architecture Chain in a fenced code block — tree from Service Binding down to each `[NODE] CLASS` pair, with labels right-aligned for readability
4. `---` divider
5. Key Classes table: columns `Node | Class | Role` — keep Role to one short phrase
6. `---` divider
7. Notes section — only if `notes` was provided; bold the key point

## Step 3 — Update INDEX.md

Read `src/abap/shared/fiori-backends/INDEX.md` and append one row, matching existing column alignment:

```
| F<id>  | <app_name>  | <bsp_app_id>  | <package>  | [<filename>](<filename>) |
```

## Step 4 — Confirm

```
✅ Registered F<fiori_id> — <app_name>
   Detail: src/abap/shared/fiori-backends/<filename>
```
