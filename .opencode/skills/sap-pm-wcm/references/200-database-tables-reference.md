# Database Tables Reference — PM-WCM
Source: Verified on Sandbox 77 (S/4HANA SP01) via ADT API — 2026-05-26
Updated: Sandbox 78 investigation (Issue 34 — BS015 IC close) — 2026-05-27

> **Note:** This file is a custom supplement, not from SAP official documentation.
> All tables verified to exist on this system. Package names confirmed via ADT search.

---

## Architecture Overview

PM-WCM has **two separate layers** sharing the same underlying tables:

| Layer | Interface | Base Tables |
|-------|-----------|-------------|
| **Classic WCM** | SAP GUI (WCM transactions) | `WCA*` tables in package `WCM` |
| **Permit to Work (PTW)** | SAP Fiori | Same `WCA*` tables, extended via EEW (Easy Enhancement Workbench) |

> PTW Fiori does **not** use entirely new tables — it extends Classic WCM tables with additional
> fields appended via `*_INCL_EEW_PS` structures. This means both layers share the same physical storage.

---

## Classic WCM — Core Object Tables

Package: `WCM`

### Primary Object Tables

| Table | Description | Maps to PTW Object | Key Field | Number Format |
|-------|-------------|-------------------|-----------|---------------|
| **WCAAP** | WCM: Application | **Work Permit** | `WAPINR` (12 chars) | `002xxxxxxxx` (e.g. `002000000001`) |
| **WCAHE** | WCM: Work Clearance Document (Header) | **Safety Certificate** + **Isolation Certificate** | `WCNR` (12 chars) | `004xxxxxxxx` (e.g. `004000000020`) |
| **WCAIT** | WCM: Work Clearance Document (Item) | **Isolation Certificate Items** | `WCNR` + `WCITM` | same as WCAHE |

> **SC vs IC in WCAHE**: Both Safety Certificate and Isolation Certificate share the same WCAHE table.
> Differentiated by `WCTYP` field: `I` = Isolation Certificate, `S` (or blank) = Safety Certificate (verify on system).
> Also by `ISLTNCERTPROCESSINGSTATUS` vs `SFTYCERTPROCESSINGSTATUS` fields — only one is populated per record.
| **WCAJ**  | WCM: Lineup | Lineup / LOTO points |
| **WCAW**  | WCM: Work Approval | Work Approval |
| **WCAT**  | WCM: Templates | WCD / WP Templates |
| **WCA2**  | WCM: Work and Requirements | Work + Safety Requirements |
| **WCAGN** | WCM: Approvals | Approval records (both Classic + PTW) |
| **WCAGNS**| WCM: Approval Segment | Approval segments (four-eyes principle) |
| **WCAD**  | WCM: Approval Group | Approval Group configuration |
| **WCAB**  | WCM: Valuation | Valuation data |
| **WCAG**  | WCM: Data for Mode-Dependent Tagging | Tagging mode data |
| **WCAK**  | WCM: Verification List (Header Data) | Verification list header |
| **WCAQ**  | WCM: Verification List (Items) | Verification list items |

### Assignment / Relationship Tables

| Table | Description |
|-------|-------------|
| **WCALA** | WCM Object ↔ WCM Object (object-to-object linkage) |
| **WCAS**  | Application ↔ Order Operation |
| **WCAF**  | Order Operation ↔ Work Clearance Document |
| **WCAE**  | Order Operation ↔ Approval Group |
| **WCACG** | WCM Object ↔ Catalog |
| **WCACD** | Operational Class ↔ PM Object |
| **WCACE** | Operational Condition ↔ Operational Class |
| **WCACM** | Current Operational Condition / Type |

### Tagging / Operational State Tables (Temporary)

| Table | Description | Key |
|-------|-------------|-----|
| **WCACH** | Temp Log: Tagging/Untagging (Time-Frame check) | — |
| **WCACI** | Temp Log: Tagging/Untagging (Conflict Check) | `OBJNR` (item-level, `WI...`) + `WCNR` + `WCITM` |
| **WCACN** | Temp Log: Tag / Test Tag | — |
| **WCACO** | Temp Log: Tagging/Untagging (Reference Object check) | — |
| **WCACS** | Temp Log: Protected Area | — |
| **WCACQ** | Log: Tagging/Untagging (Conflict Check — **persistent**) | `OBJNR` (item-level `WI...`) + `CNT` |
| **WCACNQ**| Log: Operational Tag (persistent) | — |

> **WCACQ key note**: Keyed by **item** OBJNR (`WI...`), not by IC header number.
> Query with item OBJNRs from WCAIT to find active conflict records for a specific IC.
> If WCACQ has no rows for an IC's items → all conflicts resolved at item level.
> However, CONF system status on the IC **header** (JEST/I0417) may still be active
> even when WCACQ is empty — this is the orphaned CONF scenario (Issue 34 root cause).

### Change Log Tables (`*Q` = Queue / Audit Log)

Each `*Q` table mirrors changes from its primary table for audit trail purposes.

| Log Table | Logs Changes From | Description |
|-----------|------------------|-------------|
| WCALQ  | WCALA | WCM Object ↔ WCM Object changes |
| WCASQ  | WCAS  | Application ↔ Order Operation changes |
| WCAFQ  | WCAF  | Order Operation ↔ WCD changes |
| WCAEQ  | WCAE  | Order Operation ↔ Approval Group changes |
| WCACGQ | WCACG | WCM Object ↔ Catalog changes |
| WCABQ  | WCAB  | Valuation changes |
| WCADQ  | WCAD  | Approval Group changes |
| WCATQ  | WCAT  | Template changes |
| WCAMF  | —     | Log of Work Permits (Header Data) |
| WCAMC  | —     | Log of Operational Lists (Header Data) |
| WCAME  | —     | Temp Log: Operational Lists (Items) |

### User Settings Tables

| Table | Description |
|-------|-------------|
| WCAMA | WCM: General User Settings |
| WCAMB | WCM: Plant-Specific User Settings |
| WCAMD | WCM: Plant-Specific User Settings (extended) |

---

## SAP Status Management — Tables for WCM Objects

WCM objects (WP, SC, IC header, IC item) all participate in SAP's standard Business Object status management (BS layer). Status data is stored in generic SAP tables, not WCM-specific ones.

### Object Number (OBJNR) Format

Each WCM object has a unique `OBJNR` (22-char) used as the key in status tables:

| WCM Object | OBJNR Prefix | Example |
|------------|-------------|---------|
| Work Permit (WCAAP) | `WA` + 20 digits | `WA00000000000000004301` |
| IC / SC Header (WCAHE) | `WD` + 20 digits | `WD00000000000000004958` |
| IC / SC Item (WCAIT) | `WI` + 20 digits | `WI00000000000000004959` |

> The OBJNR is stored directly in WCAAP.OBJNR, WCAHE.OBJNR, WCAIT.OBJNR.
> Use these to look up status in JEST and related tables.

### Status Tables

| Table | Type | Description | Query-able via SQL? |
|-------|------|-------------|---------------------|
| **JEST** | Transparent | Individual object statuses — one row per (OBJNR, STAT). `INACT = ''` means active, `INACT = 'X'` means inactive (historical). | ✅ Yes |
| **TJ02T** | Transparent | System status code descriptions — maps `ISTAT` (e.g. `I0417`) to `TXT04` (4-char, e.g. `CONF`) and `TXT30` (30-char description). Filter by `SPRAS = 'E'`. | ✅ Yes |
| **JSTO** | **Pool table** | Status object header — contains status profile (`STSMA`), object type (`OBTYP`), and status number (`STONR`) per OBJNR. | ❌ Cannot query directly via Open SQL or MCP tableContents |
| **TJ20** | Transparent | Status profile definitions | ✅ Yes (avoid LIKE operator) |

### Key System Status Codes for WCM (verified on Sandbox 78)

Header-level (IC/SC in WCAHE, OBJNR prefix `WD`):

| ISTAT | TXT04 | TXT30 | WCM Meaning |
|-------|-------|-------|-------------|
| I0098 | CRTE | Created | IC/SC created |
| I0175 | PREP | Prepared | IC submitted / under processing |
| I0417 | CONF | Conflict | Conflict detected on IC header (rules-based conflict warning ignored) |
| I0424 | UNT  | Untaggable | IC fully untagged — all items EUG |
| I0046 | CLSD | Closed | IC closed |

Item-level (WCAIT items, OBJNR prefix `WI`):

| ISTAT | TXT04 | TXT30 | Item Processing Stage |
|-------|-------|-------|-----------------------|
| I0403 | ITG  | Initial Status | In Planning |
| I0404 | BTG  | Tag | Plan to Tag |
| I0405 | PTAG | Tag printed | Print Tag |
| I0406 | ETG  | Tagged | Tagged ← item is currently physically tagged |
| I0407 | BUG  | Untag | Plan to Untag |
| I0408 | EUG  | Untagged | Untagged ← item physically removed |
| I0409 | BTUG | Untag Temporarily | Plan to Test (test untagging) |
| I0410 | ETUG | Temporarily Untagged | Testing Completed |
| I0431 | PTST | Test tag printed | Print Test Tag |

> **CIGN (Conflicts Ignored)** — mentioned in SAP documentation but NOT confirmed as a system status code
> in this system. Conflict state is represented by `I0417 = CONF` instead.

### How to Query Status for a WCM Object

```sql
-- Step 1: Get OBJNR from WCAHE
SELECT WCNR, OBJNR FROM WCAHE WHERE WCNR = '004000000020'

-- Step 2: Get active system statuses
SELECT OBJNR, STAT, INACT FROM JEST
WHERE OBJNR = 'WD00000000000000004958'
-- INACT = '' means status is ACTIVE; INACT = 'X' means inactive (historical)

-- Step 3: Decode status codes
SELECT ISTAT, TXT04, TXT30 FROM TJ02T
WHERE ISTAT IN ('I0098', 'I0175', 'I0417', 'I0424') AND SPRAS = 'E'
```

---

## Application Log (SLG1) — WCM Logs

WCM operations are logged under the object `LOG_WCM_ML` in the SAP Application Log.

| Table | Description | Query-able? |
|-------|-------------|-------------|
| **BALHDR** | Application Log: Header — one row per log session. Contains `LOGNUMBER`, `LOG_HANDLE`, `OBJECT`, `EXTNUMBER`, `ALDATE`, `ALTIME`, `ALUSER`. | ✅ Yes |
| **BALDAT** | Application Log: Data — stores actual messages in **cluster/binary format**. | ❌ NOT SQL-readable — requires ABAP FM `BAL_DB_LOAD` + `BAL_LOG_MSG_READ` |

### BALHDR EXTNUMBER Format

WCM logs use EXTNUMBER to identify the PTW object:

| PTW Object | EXTNUMBER Format | Example |
|------------|-----------------|---------|
| Work Permit | `WORKPERMIT{number}` | `WORKPERMIT2000000120` |
| Safety Certificate | `SAFETYCERTIFICATE{number}` | `SAFETYCERTIFICATE3000000115` |
| Isolation Certificate | `ISOLATIONCERTIFICATE{number}` | `ISOLATIONCERTIFICATE4000000020` |
| Generic header (no number) | `ISOLATIONCERTIFICATE` | (operation header log) |

> The number in EXTNUMBER is the **user-visible document number without leading zeros**.

### Reading BALHDR via SQL

```sql
-- Find all log sessions for a specific IC
SELECT LOGNUMBER, LOG_HANDLE, EXTNUMBER, ALDATE, ALTIME, ALUSER, ALTCODE
FROM BALHDR
WHERE OBJECT = 'LOG_WCM_ML'
  AND EXTNUMBER = 'ISOLATIONCERTIFICATE4000000020'
```

> To read message content from BALDAT, MCP `tableContents` is **not sufficient**.
> Requires ABAP code using `BAL_DB_LOAD` (load into memory) then `BAL_LOG_MSG_READ`.
> MCP `createObject` / `runClass` does not support creating new PROG or CLAS objects
> — use SE38/SE24 in SAP GUI or ADT IDE directly for this.

---

## PTW Fiori — Customizing / Config Tables

### Work Permit Config (Package: `VDM_EAM_WCM_PERMIT_TO_WORK`)

| Table | Description |
|-------|-------------|
| **PTWPROFILE**      | Permit to Work Profile per Planning Plant |
| **PTWPERMITTYPE**   | Work Permit Type |
| **PTWPERMITTYPETXT**| Work Permit Type Description (text table) |
| **PTWSFTYRQMT**     | Safety Requirements (catalog entries) |
| **PTWSFTYRQMTGRP**  | Safety Requirement Group |
| **PTWSFTYRQMTGRPT** | Safety Requirement Group Description |
| **PTWSFTYRQMTTXT**  | Safety Requirements Description (text table) |
| **PTWRELEVANCE**    | PTW Relevance — links PTW activation to Maintenance Order types |
| **PTWWRKPMTAPPRVL** | Approval assignments to Work Permit |
| **PTWWRKPMTASSGMT** | Safety Requirement assignments to Work Permit |
| **PTWWRKPMTPRTCFG** | Print configuration for Work Permit |

### Safety Certificate Config (Package: `VDM_EAM_WCM_SAFETY_CERTIFICATE`)

| Table | Description |
|-------|-------------|
| **PTWSFTYCERTTYPE** | Safety Certificate Type |
| **PTWSFTYCERTTYPET**| Safety Certificate Type Description |
| **PTWSFTYCERTAPPRV**| Approval assignments to Safety Certificate |
| **PTWSFTCERTASSGMT**| Safety Precaution assignments to Safety Certificate |
| **PTWSFTCERTPRTCFG**| Print configuration for Safety Certificate |

### Template Determination (Package: `VDM_EAM_WCM`)

| Table | Description |
|-------|-------------|
| **PTWDTMNTMPL** | Automatic Template Determination mapping |

---

## PTW Fiori — EEW Extension Structures

PTW Fiori extends Classic WCM base tables with additional fields via EEW (Easy Enhancement Workbench).
Extension structures follow naming convention: `{base_table}_INCL_EEW_PS` (persistence) and `_INCL_EEW_TR` (transient/UI).

| EEW Structure | Extends Base Table | PTW Object | Package |
|---------------|--------------------|------------|---------|
| WCAAP_INCL_EEW_PS      | **WCAAP** | Work Permit (live data) | VDM_EAM_WCM_PERMIT_TO_WORK |
| WCAAP_INCL_EEW_TR      | WCAAP     | Work Permit (UI/transient) | VDM_EAM_WCM_PERMIT_TO_WORK |
| WCAAP_TMPL_INCL_EEW_PS | WCAAP     | Work Permit Template | VDM_EAM_WCM_PERMIT_TO_WORK |
| WCAAP_TMPL_INCL_EEW_TR | WCAAP     | Work Permit Template (UI) | VDM_EAM_WCM_PERMIT_TO_WORK |
| WCAHE_INCL_EEW_PS      | **WCAHE** | Safety Certificate | VDM_EAM_WCM_SAFETY_CERTIFICATE |
| WCAHE_INCL_EEW_TR      | WCAHE     | Safety Certificate (UI) | VDM_EAM_WCM_SAFETY_CERTIFICATE |
| WCAHE_TMPL_INCL_EEW_PS | WCAHE     | Safety Certificate Template | VDM_EAM_WCM_SAFETY_CERTIFICATE |
| WCAHE_TMPL_INCL_EEW_TR | WCAHE     | Safety Certificate Template (UI) | VDM_EAM_WCM_SAFETY_CERTIFICATE |
| WCAGN_INCL_EEW_PS      | **WCAGN** | Approvals (WP) | VDM_EAM_WCM_PERMIT_TO_WORK |
| WCAGN_INCL_EEW_TR      | WCAGN     | Approvals (UI) | VDM_EAM_WCM_PERMIT_TO_WORK |
| WCAGN_TMPL_INCL_EEW_PS | WCAGN     | Approvals Template | VDM_EAM_WCM_PERMIT_TO_WORK |
| WCAGN_TMPL_INCL_EEW_TR | WCAGN     | Approvals Template (UI) | VDM_EAM_WCM_PERMIT_TO_WORK |

> **Isolation Certificate**: Uses `WCAIT` (WCD Item) as base table.
> No dedicated EEW include found on this system — Isolation Certificate items share the
> WCD item structure from Classic WCM.

---

## RAP Draft Tables

Used by the Fiori RAP-based app for draft/in-progress records before activation.
Package: `RAP_EAM_WCM*`

| Draft Table | Description |
|-------------|-------------|
| **WCAGNS_D** | Draft: Work Permit Approval Segment (`ZR_WORKPERMITAPPRVLSGMTDRAFTTP`) |

---

## Quick Lookup: PTW Object → Table

| PTW Object | Header/Main Table | Key Field | Key Config Tables |
|------------|------------------|-----------|-------------------|
| Work Permit | **WCAAP** | `WAPINR` | PTWPROFILE, PTWPERMITTYPE, PTWSFTYRQMT |
| Work Permit Template | **WCAAP** | `WAPINR` | PTWDTMNTMPL |
| Safety Certificate | **WCAHE** | `WCNR` | PTWSFTYCERTTYPE, PTWSFTCERTASSGMT |
| Safety Certificate Template | **WCAHE** | `WCNR` | — |
| Isolation Certificate | **WCAHE** | `WCNR` | — |
| Isolation Certificate Item | **WCAIT** | `WCNR` + `WCITM` | — |
| Approvals (all objects) | **WCAGN**, WCAGNS | — | PTWWRKPMTAPPRVL, PTWSFTYCERTAPPRV |
| Object-to-Object Links | **WCALA** | — | — |
| Order ↔ WP/SC link | **WCAS**, WCAF | — | PTWRELEVANCE |
| System Status (any object) | **JEST** | `OBJNR` | TJ02T (status code text) |
| Application Logs | **BALHDR** | `LOGNUMBER` / `LOG_HANDLE` | BALDAT (cluster, not SQL-readable) |

---

## Processing Status Codes (PTW App-Level)

These are stored in dedicated fields in WCAAP/WCAHE — separate from SAP system statuses in JEST.

### Work Permit — `WCAAP.WORKPERMITPROCESSINGSTATUS`

Observed values (verify domain for full list):

| Code | Likely Meaning | Notes |
|------|----------------|-------|
| PS00 | Planning and Preparation | Initial state |
| PS40 | Handed Out / Active | WP in use |
| PS80 | Closed | WP closed |

### Isolation Certificate — `WCAHE.ISLTNCERTPROCESSINGSTATUS`

Observed values (Sandbox 78, Issue 34):

| Code | Meaning | System Status | Evidence |
|------|---------|---------------|---------|
| IC06 | Fully Tagged | PREP | IC1 (4000000018): all items ETG (Tagged) |
| IC12 | Fully Untagged (suspected) | Should be UNT, was PREP+CONF due to bug | IC2 (4000000020): all items EUG (Untagged) |

> Full domain values not confirmed — LIKE queries not supported via MCP, domain lookup not accessible.
> Based on skill doc `68-processing-status-of-isolation-certificate.md` (14 statuses), codes appear
> to be 1-indexed: IC01=Planning&Preparation ... IC06=Fully Tagged ... IC11=Fully Untagged ... IC12=Closed.
> **IC12 = Fully Untagged is a working hypothesis** — the CONF orphan bug prevented UNT system status
> from being set even though app-level processing status was updated.

### IC Item — `WCAIT.ISLTNCERTITMPROCESSINGSTATUS`

| Code | System Status | Meaning |
|------|--------------|---------|
| ICI00 | ITG | In Planning |
| ICI01 | BTG | Plan to Tag |
| ICI02 | PTAG | Print Tag |
| ICI03 | ETG | Tagged — item physically tagged |
| ICI04 | BTUG | Plan to Test |
| ICI05 | PTST | Print Test Tag |
| ICI06 | ETUG | Testing Completed |
| ICI07 | BUG | Plan to Untag |
| ICI08 | EUG | Untagged — item physically removed |

> Confirmed: IC1 items all ICI03 (ETG active in JEST), IC2 items all ICI08 (EUG + ETUG active in JEST).
