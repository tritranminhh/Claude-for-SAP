---
name: sap-pm-wcm
description: |
  SAP Work Clearance Management (PM-WCM) full-detail reference for S/4HANA 2025 FPS01.
  Covers Permit to Work (Fiori), Classic WCM (SAP GUI), all object procedures (Work Permit,
  Safety Certificate, Isolation Certificate, templates, mass generation, LOTO/tagout, classic
  WCM architecture, order processing with WCM). Use when working with PM-WCM, WCM procedures,
  WCM configuration, WCM Fiori apps, classic WCM, or any detailed step-by-step WCM tasks.
  Reads raw section files for complete procedural accuracy.
license: proprietary
metadata:
  version: "1.0.0"
  last_verified: "2026-05-17"
  s4hana_release: "S/4HANA 2025 FPS01"
  component: "PM-WCM"
  source_dir: ".claude/skills/sap-pm-wcm/references"
---

# SAP WCM Full Reference

## CRITICAL INSTRUCTION

**For any specific procedure, step-by-step detail, or configuration setting: READ the section file directly using the Read tool.**
Do NOT rely on training memory — the section files at the path below are the authoritative source.

```
Base path: .claude/skills/sap-pm-wcm/references/
```

When user asks about a topic, identify the correct section file(s) from the index below and READ them before answering.

---

## Topic → Section File Index

### WCM Overview & Architecture

| Topic | Section File(s) |
|-------|----------------|
| WCM definition, what is PM-WCM | `01-work-clearance-management-(pm-wcm).md` |
| General info, integration prerequisites | `03-general-information.md` |
| Permit to Work complete feature set | `02-permit-to-work.md` (129KB) |
| Classic WCM purpose, integration, features | `104-classic-work-clearance-management.md` |
| Classic WCM architecture (standard/enhanced models) | `105-architecture.md` (56KB) |
| Standard model detail | `106-standard-model.md` (67KB) |
| Enhanced model detail | `107-enhanced-model.md` (67KB) |
| WCM preamble / full intro | `00-_preamble.md` (23KB) |

### WCM Objects — Fiori (Permit to Work)

| Topic | Section File(s) |
|-------|----------------|
| Work Permit object structure, tabs, fields | `04-work-permit.md` |
| Safety Certificate object structure, tabs, fields | `06-safety-certificate.md` |
| Isolation Certificate object structure, tabs, fields | `05-isolation-certificate.md` |
| Processing status overview (all objects) | `07-processing-status-overview.md` |
| Processing status — Work Permit | `15-processing-status-of-work-permit.md` |
| Processing status — Safety Certificate | `49-processing-status-of-safety-certificate.md` |
| Processing status — Isolation Certificate | `68-processing-status-of-isolation-certificate.md` |
| Processing status — Item (IC item) | `74-processing-status-of-an-item.md` |

### Work Permit Procedures (Fiori)

| Topic | Section File(s) |
|-------|----------------|
| Work Permit management process (main) | `08-work-permit-management-process.md` (253KB) |
| Working with Work Permits (intro) | `14-working-with-work-permits.md` |
| Creating new Work Permit | `16-creating-new-work-permit.md` |
| Creating WP from maintenance order | `17-creating-work-permit-with-reference-to-maintenance-order.md` |
| Creating WP from template | `18-creating-work-permit-with-reference-to-work-permit-template.md` |
| Creating WP from existing WP | `19-creating-work-permit-with-reference-to-work-permit.md` |
| Creating WP independently | `20-creating-work-permit-independently.md` |
| Preparing WP for approval | `21-preparing-work-permit-for-approval.md` |
| Assigning maintenance orders to WP | `22-assigning-maintenance-orders-to-work-permit.md` |
| Assigning safety certificates to WP | `23-assigning-safety-certificates-to-work-permit.md` |
| Assigning isolation certificates to WP | `24-assigning-isolation-certificates-to-work-permit.md` |
| Submitting WP for approval | `25-submitting-work-permit-for-approval.md` |
| Revoking submission of WP | `26-revoking-submission-of-work-permit.md` |
| Extending validity of WP | `27-extending-validity-of-work-permit.md` |
| Testing work permit (test cycle) | `28-testing-work-permit.md` |
| Preparing WP for printing | `29-preparing-work-permit-for-printing.md` |
| Validating safety precaution implementation | `30-validating-implementation-of-safety-precautions.md` |
| Validating approvals in safety certificates | `31-validating-approvals-in-safety-certificates.md` |
| Printing work permit | `32-printing-work-permit.md` |
| Handing out work permit | `33-handing-out-work-permit.md` |
| Closing work permit | `34-closing-work-permit.md` |
| Deactivating work permit | `35-deactivating-work-permit.md` |
| Cancelling work permit | `36-cancelling-work-permit.md` |
| Marking WP for deletion | `37-marking-work-permit-for-deletion.md` |

### Work Permit Template Procedures (Fiori)

| Topic | Section File(s) |
|-------|----------------|
| Working with WP templates | `38-working-with-work-permit-templates.md` |
| Creating new WP template | `39-creating-new-work-permit-templates.md` |
| Creating WP template independently | `40-creating-work-permit-template-independently.md` |
| Creating WP template with reference | `41-creating-work-permit-template-with-reference-to-an-existing.md` |
| Assigning SC templates to WP template | `42-assigning-safety-certificate-templates-to-work-permit-templa.md` |
| Assigning IC templates to WP template | `43-assigning-isolation-certificates-templates-to-work-permit-te.md` |
| Submitting WP template for approval | `44-submitting-work-permit-templates-for-approval.md` |
| Revoking submission of WP template | `45-revoking-submission-of-work-permit-template.md` |
| Using WP template as reference | `46-using-work-permit-template-as-a-reference.md` |
| Processing status changes — WP Template | `47-processing-status-changes-in-work-permit-templates.md` |

### Safety Certificate Procedures (Fiori)

| Topic | Section File(s) |
|-------|----------------|
| Working with safety certificates | `48-working-with-safety-certificates.md` |
| Creating new safety certificate | `50-creating-new-safety-certificate.md` |
| Creating SC independently | `51-creating-safety-certificate-independently.md` |
| Creating SC with reference objects | `52-creating-safety-certificate-with-reference-objects.md` |
| Assigning WPs to safety certificate | `53-assigning-work-permits-to-safety-certificate.md` |
| Submitting SC for approval | `54-submitting-safety-certificate-for-approval.md` |
| Revoking submission of SC | `55-revoking-submission-of-safety-certificate.md` |
| Printing safety certificate | `56-printing-safety-certificate.md` |
| Processing status changes — Safety Certificate | `57-processing-status-changes-in-safety-certificates.md` |
| Working with SC templates | `58-working-with-safety-certificate-templates.md` |
| Creating new SC template | `59-creating-new-safety-certificate-templates.md` |
| Creating SC template | `60-creating-new-safety-certificate-template.md` |
| Creating SC template with reference | `61-creating-safety-certificate-template-with-reference-to-an-ex.md` |
| Submitting SC template for approval | `62-submitting-safety-certificate-templates-for-approval.md` |
| Revoking submission of SC template | `63-revoking-submission-of-safety-certificate-template.md` |
| Assigning WP templates to SC template | `64-assigning-work-permit-templates-to-safety-certificate-templa.md` |
| Using SC template as reference | `65-using-safety-certificate-template-as-a-reference.md` |
| Processing status changes — SC Template | `66-processing-status-changes-in-safety-certificate-templates.md` |

### Isolation Certificate Procedures (Fiori)

| Topic | Section File(s) |
|-------|----------------|
| Working with isolation certificates | `67-working-with-isolation-certificates.md` |
| Creating new isolation certificate | `69-creating-new-isolation-certificate.md` |
| Creating IC independently | `70-creating-isolation-certificate-independently.md` |
| Creating IC with reference objects | `71-creating-isolation-certificate-with-reference-objects.md` |
| Working with isolation items | `72-working-with-isolation-items.md` |
| Operational cycle of an item | `73-operational-cycle-of-an-item.md` |
| Conflict checks | `75-conflict-checks.md` |
| Rules-based conflicts | `76-rules-based-conflicts.md` |
| Operational phase-based conflicts | `77-operational-phase-based-conflicts.md` |
| Work permit related checks | `78-work-permit-related-checks.md` |
| IC processing check | `79-isolation-certificate-processing-check.md` |
| Permit testing needed for isolation test cycle | `80-permit-testing-needed-for-isolation-test-cycle.md` |
| Permit closure needed for de-isolation | `81-permit-closure-needed-for-de-isolation.md` |
| Object reference check | `82-object-reference-check.md` |
| Assigning WPs to isolation certificate | `83-assigning-work-permits-to-isolation-certificate.md` |
| Submitting IC for processing | `84-submitting-isolation-certificate-for-processing.md` |
| Approvals in isolation certificate | `85-approvals-in-isolation-certificate.md` |
| Revoking submission of IC | `86-revoking-submission-of-isolation-certificate.md` |
| Printing isolation certificate | `87-printing-isolation-certificate.md` |
| Output management for IC | `88-output-management-for-isolation-certificate.md` |
| Form templates for IC | `89-form-templates-for-isolation-certificate.md` |
| Form templates for IC items | `90-form-templates-for-isolation-certificate-items.md` |
| Processing status changes — Isolation Certificate | `91-processing-status-changes-in-isolation-certificates.md` |
| Working with IC templates | `92-working-with-isolation-certificate-templates.md` |
| Creating new IC template | `93-creating-new-isolation-certificate-templates.md` |
| Creating IC template | `94-creating-new-isolation-certificate-template.md` |
| Creating IC template with reference | `95-creating-isolation-certificate-template-with-reference-to-an.md` |
| Submitting IC template for processing | `96-submitting-isolation-certificate-templates-for-processing.md` |
| Revoking submission of IC template | `97-revoking-submission-of-isolation-certificate-template.md` |
| Assigning WP templates to IC template | `98-assigning-work-permit-templates-to-isolation-certificate-tem.md` |
| Using IC template as reference | `99-using-isolation-certificate-template-as-a-reference.md` |
| Processing status changes — IC Template | `100-processing-status-changes-in-isolation-certificate-templates.md` |

### Cross-Cutting Features (Fiori)

| Topic | Section File(s) |
|-------|----------------|
| Authorization objects and business roles | `09-authorization-objects-and-business-roles.md` |
| App extensibility (key user) | `10-app-extensibility-in-permit-to-work.md` |
| Customizing settings (SPRO) | `12-customizing-settings.md` (17KB) |
| Mass generation of PTW objects (PTWMASSGEN) | `101-mass-generation-of-permit-to-work-objects.md` |
| Automatic template determination | `102-automatic-template-determination.md` |
| Application logs (LOG_WCM_ML) | `103-application-logs.md` |
| Permit to Work Overview app (full UI walkthrough) | `13-using-the-permit-to-work-overview.md` (372KB) |

### Classic WCM Objects & Features

| Topic | Section File(s) |
|-------|----------------|
| Work Permit Management (Classic) | `108-work-permit-management.md` |
| Order (Classic WCM) | `109-order.md` (71KB) |
| Operations | `110-operations.md` (38KB) |
| WCM Object | `111-wcm-object.md` |
| Work Approval | `112-work-approval.md` (64KB) |
| Application | `113-application.md` |
| Work Clearance Application | `114-work-clearance-application.md` (67KB) |
| Additional Applications | `115-additional-applications.md` |
| Work Clearance Document (WCD) | `116-work-clearance-document.md` |
| WCD Template | `117-wcd-template.md` |
| Operational WCD | `118-operational-wcd.md` (28KB) |
| Lineup | `119-lineup.md` |
| Lineup Template | `120-lineup-template.md` |
| Operational Lineup | `121-operational-lineup.md` |
| Lockout/Tagout (LOTO) | `122-lockouttagout.md` |
| Operational Cycle | `123-operational-cycle.md` (47KB) |
| Check/Simulation | `124-checksimulation.md` (42KB) |
| Check tagged or untagged | `125-check-tagged-or-untagged.md` |
| Check completeness and correctness | `126-check-completeness-and-correctness.md` |
| Check test cycle | `127-check-test-cycle.md` |
| Check untagging | `128-check-untagging.md` |
| Check time frame | `129-check-time-frame.md` |
| Check reference object | `130-check-reference-object.md` |
| Check conflict | `131-check-conflict.md` |
| Conflict rules | `132-conflict-rules.md` |
| Operational Protection | `133-operational-protection.md` (50KB) |
| Adjust untagging | `134-adjust-untagging.md` |
| Clipboard | `135-clipboard.md` |
| List comparison | `136-list-comparison.md` |
| Graphic WCM planning | `137-graphic-wcm-planning.md` (33KB) |
| Mobile processing | `138-mobile-processing.md` (75KB) |
| Data flow | `139-data-flow.md` (21KB) |
| Mode-dependent tagging | `140-mode-dependent-tagging.md` |
| Stepwise tagging | `141-stepwise-tagging.md` |
| Current operational condition/type | `142-current-operational-conditiontype.md` |
| Assignments | `143-assignments.md` |
| Approvals (Classic) | `144-approvals.md` (44KB) |
| Partner | `145-partner.md` |
| Document | `146-document.md` |
| Catalog | `147-catalog.md` |
| Reference object and object list | `148-reference-object-and-object-list.md` |
| Object services | `149-object-services.md` |
| Authorizations (Classic WCM) | `150-authorizations.md` |
| Electronic signature | `151-electronic-signature.md` |
| Printing (Classic WCM) | `152-printing.md` |
| Printing the work permit (Classic) | `153-printing-the-work-permit.md` |
| Printing operational lists | `154-printing-operational-lists.md` |
| Printing operational tags | `155-printing-operational-tags.md` |
| Multiple usage of operational tags | `156-multiple-usage-of-operational-tags.md` |
| User-specific settings | `157-user-specific-settings.md` |
| View profiles for WCM objects | `158-view-profiles-for-wcm-objects.md` |
| List processing using selection variants | `159-list-processing-using-selection-variants.md` |
| Order processing with WCM | `160-order-processing-with-work-clearance-management.md` |
| Activation of WCM for orders | `161-activation-of-work-clearance-management-for-orders.md` |
| Valuation | `162-valuation.md` (37KB) |
| Order processing without valuation | `163-order-processing-without-valuation.md` (151KB) |
| Order processing with valuation | `164-order-processing-with-valuation.md` (174KB) |
| Order processing with approval groups | `165-order-processing-with-approval-groups.md` (64KB) |
| Automatic generation of WCM objects | `166-automatic-generation-of-wcm-objects.md` (60KB) |

### Database Tables & Data Model

> Custom supplement — verified on Sandbox 77, 2026-05-26. Not from SAP official docs.

| Topic | Section File(s) |
|-------|----------------|
| All PM-WCM database tables (Classic + PTW), EEW extensions, RAP draft tables, quick lookup | `200-database-tables-reference.md` |

---

## Bundled Reference Files

All 168 section files are in `references/`. Naming: `{NN}-{topic}.md` where NN is the section number.

Key large files — read on demand, do not pre-load:

| File | Size | Content |
|------|------|---------|
| `references/13-using-the-permit-to-work-overview.md` | 372KB | Complete PTW Overview UI walkthrough |
| `references/08-work-permit-management-process.md` | 253KB | Main WP management process |
| `references/164-order-processing-with-valuation.md` | 174KB | Classic WCM order with valuation |
| `references/163-order-processing-without-valuation.md` | 151KB | Classic WCM order without valuation |
| `references/02-permit-to-work.md` | 129KB | Permit to Work complete feature set |

---

## Related Skills

- **sap-abap**: For WCM BAdI implementation and ABAP enhancements
- **sap-abap-cds**: For CDS views over WCM tables
- **sapui5 / sap-fiori-tools**: For Fiori app extensions
