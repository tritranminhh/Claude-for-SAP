# SAP Output Control — Extended Reference

## TCode APOC_OPD_SUPPORT — Details

### Purpose

Imports BRF+ applications for Output Parameter Determination (OPD) into the system.
By default, BRF+ apps for OPD are **not pre-installed** — without running this TCode first,
the *Select Business Rules* dropdown in the OPD Fiori app will be empty.

Each BRF+ app maps 1:1 to one **Application Object Type**.
Only import apps that are in scope — no need to import all object types at once.

### Tool Actions

| Action | Description |
|--------|-------------|
| **Create/overwrite OPD application** | Main import action. Imports BRF+ app for selected Application Object Type. Overwrite = reset to SAP default. |
| **Remove Unused Default Content** | Cleans up decision table rows that were imported but are not needed |
| **Download Decision Table Content** | Exports current decision table to file — use as backup before overwriting |
| **Upload Decision Table Content** | Restores a previously exported decision table |
| **Activate BRF+ Application** | Activates the app after manual edits in BRF+ (TCode `BRF+`) |

### When Customizing Request Is Required

If change recording is active on the client, SAP will prompt for a Customizing Transport Request
when running APOC_OPD_SUPPORT. Enter a valid request or create a new one.

---

## BRF+ Application Management (TCode `BRF+`)

After importing via APOC_OPD_SUPPORT, you can view and edit the BRF+ app directly in TCode `BRF+`.

### Delete Options

Two ways to delete a BRF+ app:

1. **Mark for deletion** — flags the app, does not remove immediately
2. **Delete** — removes immediately within the TCode

For cleanup via ABAP report:
- Report **`FDT_DELETE`** (SAP Note 2801226) — deletes BRF+ apps programmatically

---

## SM30 Views — Quick Reference

| View | SPRO Path | Purpose |
|------|-----------|---------|
| `APOC_I_OUTP_TYPV` | Output Control → Define Output Types | Register output types per Application Object Type |
| `APOC_C_FORMV` | Output Control → Assign Form Templates | Link form template IDs to output types |
| `APOC_C_EMAILTV` | Output Control → Assign Email Templates | Link email template IDs to output types |

All three are under SPRO: *Cross-Application Components → Output Control*

---

## Application Object Types — Isolation Certificate

| Object | Application Object Type | Notes |
|--------|------------------------|-------|
| IC header (certificate) | `ISOLATION_CERTIFICATE` | Full certificate document |
| IC items (LOTO tags) | `ISOLATION_CERTIFICATE_ITEM` | Individual isolation tags |

---

## Standard Form Templates

### Isolation Certificate Header

| Field | Value |
|-------|-------|
| Application Object Type | `ISOLATION_CERTIFICATE` |
| Output Type | `ISOLATION_CERTIFICATE_HEADER` |
| Form Type | Output Forms (Gateway interface) |
| Form Template ID | `ASM_ISLTN_CERTIFICATE_HEADER` |
| Email Template ID | `ASM_ISLTN_CERTIFICATE_HEADER` |

### Isolation Certificate Items

| Field | Value |
|-------|-------|
| Application Object Type | `ISOLATION_CERTIFICATE_ITEM` |
| Output Type | `ISOLATION_CERTIFICATE_ITEM` |
| Form Type | Output Forms (Gateway interface) |
| Form Template ID | `ASM_ISLTN_CERTIFICATE_ITEM` |
| Email Template ID | `ASM_ISLTN_CERTIFICATE_ITEM` |

---

## OPD Determination Steps — Detail

The Fiori app **Output Parameter Determination** processes rules in this order:

1. **Output Type** — business rules (via BRF+ decision table) control which output types fire
2. **Printer Settings** — print queue name and copy count
3. **Channel** — `Print` or `Email` (both can be active simultaneously)
4. **Form Template** — which PDF template to use for this output type
5. **Receiver** — recipient address. Role `XX` is mandatory (system default recipient)
6. **Output Relevance** — conditions: e.g. only trigger on status change to Approved

### Dispatch Time

| Option | Behavior |
|--------|----------|
| Immediate | Output sent as soon as the triggering event occurs |
| Scheduled | Output queued; requires a background job (SM37 or Fiori app) to process the queue |

---

## Output Form Extension (Adobe LiveCycle Designer)

Standard SAP PDF templates can be extended by key users:

- Tool: **Adobe LiveCycle Designer**
- Source: SAP NetWeaver 7.5 → UI Technologies → SAP Interactive Forms by Adobe
- Path: *Providing Output Forms and Interactive Offline Forms → Defining Form Templates → Defining the Layout*
- Fields available in form data connection can be added to layout without ABAP changes

---

## How This Differs from Work Permit Print Configuration

Work Permit uses WCM-specific SPRO settings:

| Object | Configuration Area |
|--------|-------------------|
| Work Permit | SPRO → PM-WCM → `ptwwrkpmtprtcfg` (WCM print settings) |
| Isolation Certificate | SPRO → Cross-Application Components → Output Control + BRF+ (APOC_OPD_SUPPORT) |
| Safety Certificate | SPRO → Cross-Application Components → Output Control + BRF+ (APOC_OPD_SUPPORT) |

These are completely separate — configuring one does not affect the other.

ADS (Adobe Document Services) is shared infrastructure. If ADS is confirmed working (e.g. for WP),
no ADS re-setup is needed for IC.

---

## SAP Notes Reference

| Note | Title | Relevance |
|------|-------|-----------|
| **3615347** | APOC_OPD_SUPPORT — official guide | Primary reference for S4CORE 109+ |
| **2248229** | Import BRF+ via XML | Old method, deprecated. Use APOC_OPD_SUPPORT instead. |
| **2801226** | FDT_DELETE report | Delete BRF+ applications programmatically |

---

## Blog Reference

- **soundofabap.blogspot.com/2025/03/brf-output-determination.html** — BRF+ Output Determination
  walkthrough. Confirms: no ABAP exits needed; 8-step configuration; IDocs not supported in BRF+ OPD.

---

## Related Skills

- **sap-pm-wcm** — WCM object procedures (IC/WP/SC lifecycle). See sections 87–90 for IC printing
  and output management detail.
- **sap-abap** — If custom BAdI or ABAP extension of output logic is needed
