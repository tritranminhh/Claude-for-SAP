# Authorizations
Source: SAP S/4HANA 2025 FPS01 – PM-WCM

## <a id="_Toc229173735"></a>Use

In [Work Clearance Management](104-classic-work-clearance-management.md) , various authorization objectsand authorization profilesare required\. For more information about the SAP authorization concept, see [Users and Roles \(BC\-SEC\-USR\)](https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/e72f747389b340229f7fa343975bfa57/4f49ac8f67502893e10000000a42189b.html?locale=en-US&state=PRODUCTION&version=2025.001) \.

## <a id="_Toc229173736"></a>Features

The following table shows you the authorization objects and authorization profiles that are used in Work Clearance Management\.

**Authorization Objects**

| Authorization Object | Description | Authorization Field (See also Legend) | Use |
|---|---|---|---|
| `S_TCODE` | Transaction code | \(TCODE\) | All transactions |
| `I_BEGRP` | Authorization group | \(TCODE, BEGRP\) | All [WCM objects](111-wcm-object.md) , [lineup](119-lineup.md) |
| `I_INGRP` | Planner group | \(TCODE, IWERK, INGRP\) | All WCM objects, lineup |
| `I_IWERK` | Planning plant | \(TCODE, IWERK\) | All WCM objects, lineup |
| `I_SOGEN` | [Approvals](144-approvals.md) | \(SWERK, PMSOG\) | All WCM objects |
| `I_CONFLICT` | [Checks/simulations](124-checksimulation.md) | \(IWERK, WC\_CONFTYP\) | [Operational WCDs](118-operational-wcd.md) |
| `I_WCUSE` | Uses | \(IWERK, OBJART, OBJTYP, WCUSE, AKTTYP\) | All WCM objects |
| `I_FCODE` | Function codes | \(IWERK, OBJART, OBJTYP, WC\_FCODE\) | All WCM objects |
| `I_VAL` | [Valuation](162-valuation.md) | \(IWERK, VAL\) | [Order](109-order.md), [Operation](110-operations.md) |

**Legend for the Authorization Fields**

| Authorization Field | Description |
|---|---|
| AKTTYP | Activity type \(Create, change, display\) |
| BEGRP | Authorization group |
| INGRP | Planner group |
| IWERK | Planning plant |
| OBJART | Object type \( [Work approval](112-work-approval.md) , [Application](122-lockouttagout.md) , [Work clearance](116-work-clearance-document.md) [document](116-work-clearance-document.md) \), lineup |
| OBJTY | Object category \( [Work clearance application](114-work-clearance-application.md) , [additional](115-additional-applications.md) [application](115-additional-applications.md) , [WCD template](117-wcd-template.md) , Operational WCD\) |
| PMSOG | [Approval](144-approvals.md) |
| TCODE | Transaction code |
| VAL | Valuation |
| WC\_CONFTYP | [Conflict category](124-checksimulation.md) |
| WC\_FCODE | Function code |
| WCUSE | Use of WCM object |

**Authorization Profiles**

| Authorization Profile | Description |
|---|---|
| `I_WCM_ALL` | All authorizations for Work Clearance Management |
| `I_CONF_ALL` | All authorizations for checks and simulations |
| `I_FCODE_ALL` | All authorizations for function codes |
| `I_WCUSE_ALL` | All authorizations for uses |
| `I_VAL_ALL` | All authorizations for the valuation |
| `I_PM_ALL` | All authorizations for Plant Maintenance \(PM\) |

See also:

[Electronic Signature](151-electronic-signature.md)
