# Authorization Objects and Business Roles
Source: SAP S/4HANA 2025 FPS01 – PM-WCM

The following business roles and authorization objects are available in Permit to Work\. These roles and objects are verified automatically during the authorization process\.

## Business Roles Based Access Overview

| Persona | Business Role | Apps |
|---|---|---|
| Maintenance Planner | `SAP_BR_MAINTENANCE_PLANNER` | Create Work Permit Request, Manage Work Permits, Manage Work Permit Templates, Manage Safety Certificates, Manage Safety Certificate Templates, Permit to Work Overview, Manage Isolation Certificates, Manage Isolation Certificate Templates, Generate Permit to Work Objects, Manage Determination of Permit Template |
| Industrial Hygienist | `SAP_BR_INDUSTRIAL_HYGIENIST` | Manage Work Permits, Manage Work Permit Templates, Manage Safety Certificates, Manage Safety Certificate Templates, Permit to Work Overview, Manage Isolation Certificates, Manage Isolation Certificate Templates, Generate Permit to Work Objects, Manage Determination of Permit Template |
| Plant Manager | `SAP_BR_PLNT_MNGR_WRK_SAFETY` | Manage Work Permits, Manage Work Permit Templates, Manage Safety Certificates, Manage Safety Certificate Templates, Permit to Work Overview, Manage Isolation Certificates, Manage Isolation Certificate Templates, Generate Permit to Work Objects, Manage Determination of Permit Template |

## Authorization Objects and User Actions

To restrict create/manage/display access, use the authorization objects below\.

| Authorization Object | User Action |
|---|---|
| `I_WCUSE` | Create work permit / work permit template / safety certificate / safety certificate template / isolation certificate / isolation certificate template |
| `I_WCUSE` | Edit work permit / work permit template / safety certificate / safety certificate template / isolation certificate / isolation certificate template |
| `I_WCUSE` | Display work permit / work permit template / safety certificate / safety certificate template / isolation certificate / isolation certificate template |
| `I_SOGEN` | Approve work permit / work permit template / safety certificate / safety certificate template / isolation certificate / isolation certificate template |
| `I_SOGEN` | Revoke approval of work permit / work permit template / safety certificate / safety certificate template / isolation certificate / isolation certificate template |
| `I_FCODE` (WC\_FCODE: PREP) | Submit work permit / work permit template / safety certificate / safety certificate template / isolation certificate / isolation certificate template for approval |
| `I_FCODE` (WC\_FCODE: HPRP) | Revoke work permit / work permit template / safety certificate / safety certificate template / isolation certificate / isolation certificate template |
| `I_FCODE` (FCODE: EXTEND) | Extend work permit validity |
| `I_FCODE` (WC\_FCODE: PRI0) | Print work permit / work permit template / safety certificate / safety certificate template / isolation certificate / isolation certificate template |
| `I_FCODE` (WC\_FCODE: TENT) | Authorization for test cycle in work permit |
| `I_FCODE` (WC\_FCODE: WPHO) | Hand out work permit |
| `I_FCODE` (WC\_FCODE: WPHO) | Return work permit |
| `I_FCODE` (WC\_FCODE: INAC) | Activate work permit / work permit template / safety certificate / safety certificate template |
| `I_FCODE` (WC\_FCODE: INAC) | Deactivate work permit / work permit template / safety certificate / safety certificate template |
| `I_FCODE` (WC\_FCODE: REJC) | Cancel work permit / work permit template / safety certificate / safety certificate template / isolation certificate / isolation certificate template |
| `I_FCODE` (WC\_FCODE: DLTE) | Set deletion flag for work permit / work permit template / safety certificate / safety certificate template / isolation certificate / isolation certificate template |
| `I_FCODE` (WC\_FCODE: CLSD) | Close work permit / work permit template / safety certificate / safety certificate template / isolation certificate / isolation certificate template |

## Authorization Objects for Items in Isolation Certificate

| Authorization Object | User Action |
|---|---|
| `I_FCODE` (WC\_FCODE: BTG) | Plan to Tag |
| `I_FCODE` (WC\_FCODE: PTAG) | Print Tag |
| `I_FCODE` (WC\_FCODE: ETG) | Tagged |
| `I_FCODE` (WC\_FCODE: BTUG) | Plan to Test |
| `I_FCODE` (WC\_FCODE: PTST) | Print Test Tag |
| `I_FCODE` (WC\_FCODE: ETUG) | Testing Completed |
| `I_FCODE` (WC\_FCODE: BUG) | Plan to Untag |
| `I_FCODE` (WC\_FCODE: EUG) | Untagged |

## Additional Authorization Objects for Order-Specific Data

The following authorization objects are required to access the order specific data in WCM:

| Authorization Object | Purpose |
|---|---|
| `I_BEGRP` | Authorization for authorization group in plant maintenance |
| `I_INGRP` | Authorization for the maintenance planner group |
| `B_BUP_PCPT` | Authorization to view, block or unblock a business partner |
| `F_KNA1_GEN` | Authorization to process general customer data |
| `F_LFA1_GEN` | Authorization to process general vendor data |
| `B_BUP_DCPD` | Authorization to define authorizations required for processing business partner data according to the data controller and purpose it is assigned to |
| `I_CONFLICT` | Authorization to ignore the conflicts in isolation certificate |
