---
name: sap-brf+
description: |
  SAP BRF+ (Business Rule Framework Plus) for Output Parameter Determination (OPD) in S/4HANA.
  Covers TCode APOC_OPD_SUPPORT for BRF+ app import, SM30 customizing views (APOC_I_OUTP_TYPV,
  APOC_C_FORMV, APOC_C_EMAILTV), Fiori Output Parameter Determination app configuration, form
  template assignment, and dispatch setup. Use when configuring output control for S/4HANA
  business objects (Isolation Certificate, Work Permit, Sales Order, etc.), importing BRF+ apps
  for OPD, setting up output types and form templates, or working with APOC_OPD_SUPPORT,
  BRF+ TCode, or Cross-Application Components Output Control customizing.
license: proprietary
metadata:
  version: "1.0.0"
  last_verified: "2026-06-01"
  s4hana_release: "S/4HANA 2025 FPS01"
  source: "SAP Help S/4HANA 2025 FPS01"
---

# SAP BRF+ — Output Parameter Determination

## Concepts

**Output Management** in S/4HANA uses a layered approach:

```
BRF+ App (business rules engine)
    └── Output Parameter Determination (OPD) — Fiori app / TCode OPD
            ├── Output Type       (what to print)
            ├── Form Template     (PDF layout)
            ├── Channel           (Print / Email)
            ├── Printer Settings  (queue, copies)
            ├── Receiver          (role XX mandatory)
            └── Output Relevance  (trigger conditions)
```

- **BRF+** = Business Rule Framework Plus. Stores decision tables for OPD rules. Must be imported per Application Object Type before the Fiori OPD app works.
- **Application Object Type** = the business object (e.g. `ISOLATION_CERTIFICATE`). Each has its own BRF+ app and output types.
- SAP Output Control (Cross-Application Components) is independent from WCM-specific SPRO print settings.

---

## Setup Workflow

### 1 — Import BRF+ App

TCode: **`APOC_OPD_SUPPORT`**

```
APOC_OPD_SUPPORT
  → Create/overwrite OPD application
  → Select Application Object Type
  → Execute
```

- Only import apps in scope — no need to import all object types at once.
- If change recording is active → enter a Customizing Request when prompted.
- ⚠️ *Overwrite* resets decision tables to SAP default — backup first via *Download Decision Table Content*.

See [REFERENCE.md](REFERENCE.md) for full list of APOC_OPD_SUPPORT tool actions.

---

### 2 — Define Output Types

SPRO: *Cross-Application Components → Output Control → Define Output Types*
SM30: view **`APOC_I_OUTP_TYPV`**

| Application Object Type      | Output Type                    |
|------------------------------|--------------------------------|
| `ISOLATION_CERTIFICATE`      | `ISOLATION_CERTIFICATE_HEADER` |
| `ISOLATION_CERTIFICATE_ITEM` | `ISOLATION_CERTIFICATE_ITEM`   |

---

### 3 — Assign Form Templates

SPRO: *Cross-Application Components → Output Control → Assign Form Templates*
SM30: view **`APOC_C_FORMV`**

| Application Object Type      | Output Type                    | Form Type                        | Form Template ID               |
|------------------------------|--------------------------------|----------------------------------|--------------------------------|
| `ISOLATION_CERTIFICATE`      | `ISOLATION_CERTIFICATE_HEADER` | Output Forms (Gateway interface) | `ASM_ISLTN_CERTIFICATE_HEADER` |
| `ISOLATION_CERTIFICATE_ITEM` | `ISOLATION_CERTIFICATE_ITEM`   | Output Forms (Gateway interface) | `ASM_ISLTN_CERTIFICATE_ITEM`   |

---

### 4 — Assign Email Templates (if using email channel)

SPRO: *Cross-Application Components → Output Control → Assign Email Templates*
SM30: view **`APOC_C_EMAILTV`**

| Application Object Type      | Output Type                    | Email Template ID              |
|------------------------------|--------------------------------|--------------------------------|
| `ISOLATION_CERTIFICATE`      | `ISOLATION_CERTIFICATE_HEADER` | `ASM_ISLTN_CERTIFICATE_HEADER` |
| `ISOLATION_CERTIFICATE_ITEM` | `ISOLATION_CERTIFICATE_ITEM`   | `ASM_ISLTN_CERTIFICATE_ITEM`   |

---

### 5 — Configure OPD Rules in Fiori

Fiori app: **Output Parameter Determination**

Configure in order for each Application Object Type:

1. **Output Type** — which output types apply and under what conditions
2. **Printer Settings** — print queue, number of copies
3. **Channel** — `Print` or `Email`
4. **Form Template** — link to PDF template
5. **Receiver** — at least one entry with role **`XX`** (mandatory)
6. **Output Relevance** — conditions that trigger output

Dispatch time: *Immediate* or *Scheduled* (if Scheduled → set up background job via SM37).

---

## Related Information

- [REFERENCE.md](REFERENCE.md) — APOC_OPD_SUPPORT actions, BRF+ TCode management, SAP Notes, Adobe form extension
- SAP Note **3615347** — APOC_OPD_SUPPORT official guide (S4CORE 109+)
- SAP Note **2248229** — old XML import method (deprecated)
- SAP Note **2801226** — delete BRF+ app via report `FDT_DELETE`
- Related skill: **sap-pm-wcm** — WCM object procedures (IC/WP/SC lifecycle, printing steps)
