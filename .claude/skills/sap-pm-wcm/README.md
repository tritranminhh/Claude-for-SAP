# SAP PM-WCM Full Reference Skill

Full-detail Claude Code skill for SAP PM-WCM (Work Clearance Management) on S/4HANA 2025 FPS01.

## Overview

This skill enables precise, step-by-step guidance for all WCM procedures in SAP S/4HANA 2025 FPS01. Unlike summarized references, it routes Claude directly to the authoritative section files from the official SAP Help content (converted from `PM-WCM.docx`), ensuring complete procedural accuracy.

Covers both **Permit to Work** (Fiori apps) and **Classic Work Clearance Management** (SAP GUI).

## Keywords

### Core Module
- Work Clearance Management
- PM-WCM
- WCM
- Permit to Work
- PTW
- Work Permit
- Safety Certificate
- Isolation Certificate
- LOTO
- Lockout Tagout

### Permit to Work — Fiori Apps
- Create Work Permit Request
- Manage Work Permits
- Manage Safety Certificates
- Manage Isolation Certificates
- Manage Work Permit Templates
- Manage Safety Certificate Templates
- Manage Isolation Certificate Templates
- Permit to Work Overview
- Generate Permit to Work Objects
- Manage Determination of Permit Template
- PTWMASSGEN
- mass generation
- automatic template determination

### WCM Objects & Lifecycle
- work permit lifecycle
- safety certificate lifecycle
- isolation certificate lifecycle
- work permit approval
- submit for approval
- revoke submission
- hand out work permit
- return work permit
- close work permit
- cancel work permit
- extend validity
- deactivate work permit
- mark for deletion
- test cycle
- print work permit
- print safety certificate
- print isolation certificate

### Isolation Items & Tagging
- isolation item
- operational cycle
- tagging
- untagging
- plan to tag
- tagged
- plan to untag
- untagged
- test cycle item
- LOTO item
- conflict check
- rules-based conflict
- operational phase conflict
- stepwise tagging
- mode-dependent tagging

### Classic WCM (SAP GUI)
- Classic Work Clearance Management
- Work Clearance Application
- Work Clearance Document
- WCD
- Work Approval
- operational lineup
- lineup template
- WCD template
- operational WCD
- operational protection
- graphic WCM planning
- mobile processing
- check tagged
- check untagged
- check completeness
- check test cycle
- check time frame
- check conflict
- conflict rules
- adjust untagging
- clipboard WCM
- list comparison
- valuation WCM
- approval group
- standard model WCM
- enhanced model WCM
- order processing WCM
- automatic generation WCM objects

### Configuration & Authorization
- WCM customizing
- SPRO WCM
- authorization object I_WCUSE
- authorization object I_SOGEN
- authorization object I_FCODE
- authorization object I_BEGRP
- authorization object I_INGRP
- WC_FCODE
- business role SAP_BR_MAINTENANCE_PLANNER
- business role SAP_BR_INDUSTRIAL_HYGIENIST
- business role SAP_BR_PLNT_MNGR_WRK_SAFETY
- app extensibility
- key user adaptation
- application logs LOG_WCM_ML

### Integration
- maintenance order WCM
- PM order WCM
- work order permit
- object list
- reference object
- functional location WCM
- equipment WCM
- business partner WCM
- electronic signature WCM

## Installation

Add this skill to your project's `.claude/skills/` directory:

```powershell
# From your project root
# Path: .claude/skills/sap-pm-wcm/
```

To share with another project, copy the entire `sap-pm-wcm/` folder into that project's `.claude/skills/`.

## Usage Examples

### Fiori — Work Permit Procedures

```
How do I hand out a work permit in S/4HANA?
```

```
What are the steps to close a work permit after all work is complete?
```

```
How do I extend the validity of an approved work permit?
```

### Isolation Certificate

```
What is the operational cycle for an isolation item?
What are the conflict check rules in isolation certificates?
```

### Classic WCM

```
Explain the difference between standard model and enhanced model in Classic WCM.
How does order processing work with WCM valuation?
```

### Authorization

```
What authorization objects control work permit approval in PM-WCM?
Which business roles are needed for the Permit to Work Fiori apps?
```

### Templates & Mass Generation

```
How do I use a work permit template as a reference when creating a new work permit?
How does automatic template determination work in PTWMASSGEN?
```

## Skill Contents

```
sap-pm-wcm/
├── SKILL.md                         # Main skill — topic-to-file router
├── README.md                        # This file
├── references/                      # 166 section files (authoritative source)
│   ├── 01-work-clearance-management-(pm-wcm).md
│   ├── 02-permit-to-work.md         # 129KB — full PTW feature set
│   ├── 08-work-permit-management-process.md  # 253KB — main WP process
│   ├── 13-using-the-permit-to-work-overview.md  # 372KB — full UI walkthrough
│   ├── ... (166 files total, numbered 01–166)
│   └── images/                      # 35 extracted diagrams (PNG/JPG)
│       ├── 08-work-permit-management-process-img1.jpg
│       ├── 13-using-the-permit-to-work-overview-img1.jpg
│       └── ...
└── templates/                       # Prompt and document templates
    ├── work-permit-request.md       # Structured WP request form
    ├── safety-certificate-checklist.md
    ├── isolation-certificate-item-list.md
    └── wcm-gap-analysis.md          # Gap analysis template for WCM implementation
```

## Documentation Source

Content extracted from official SAP Help Portal documentation:

- **Source**: SAP S/4HANA 2025 FPS01 — Component PM-WCM
- **Origin file**: `PM-WCM.docx` (SAP Help Portal export)
- **Processing**: Converted via `scripts/docx2md.py`, cleaned and cross-linked
- **SAP Help Portal**: [PM-WCM — Work Clearance Management](https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE?locale=en-US&version=2025.001)

### Content Coverage

| Domain | Section Files | Key Topics |
|--------|--------------|------------|
| Overview & Architecture | 01–03, 104–107 | WCM definition, PTW vs Classic, standard/enhanced model |
| WCM Objects (Fiori) | 04–06, 15, 49, 68, 74 | Work Permit, Safety Certificate, Isolation Certificate, processing status |
| Work Permit Procedures | 08, 14–37 | Full lifecycle: create → approve → hand out → close |
| Work Permit Templates | 38–47 | Template creation, approval, using as reference |
| Safety Certificate Procedures | 48–66 | Full lifecycle + templates |
| Isolation Certificate Procedures | 67–100 | Full lifecycle + items + conflict checks + templates |
| Cross-Cutting (Fiori) | 09–13, 101–103 | Auth, extensibility, customizing, mass generation, app logs |
| Classic WCM Objects | 108–123 | Order, WCD, Lineup, Operational Cycle, LOTO |
| Classic WCM Features | 124–166 | Checks, simulation, protection, printing, mobile, valuation, order processing |

**Total**: 166 section files · 35 diagram images

## Maintenance

### Updating Content

When a new S/4HANA FPS is released:

1. Export updated `PM-WCM.docx` from SAP Help Portal
2. Re-run `scripts/docx2md.py` to regenerate section files
3. Re-apply link replacement and image extraction scripts
4. Update `metadata.last_verified` and `s4hana_release` in `SKILL.md`
5. Update this README's source version

### Version History

- **1.0.0** (2026-05-17): Initial release — 166 section files, 35 extracted diagrams, full internal cross-linking

## Related Skills

- `sap-abap` — For WCM BAdI implementation and ABAP enhancements
- `sap-abap-cds` — For CDS views over WCM tables
- `sap-fiori-tools` — For Fiori app extensions in PTW

---

**Last Updated**: 2026-05-17
**Source Release**: SAP S/4HANA 2025 FPS01
**Component**: PM-WCM
