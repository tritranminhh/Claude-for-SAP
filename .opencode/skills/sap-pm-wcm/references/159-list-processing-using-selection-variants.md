# List Processing Using Selection Variants
Source: SAP S/4HANA 2025 FPS01 – PM-WCM

## <a id="_Toc229173764"></a>Use

In [Work Clearance Management](104-classic-work-clearance-management.md) , list processing is used during the processing of all [WCM objects](111-wcm-object.md) \. If you often use the same selection criteria to create lists, you can save these criteria as selection variantsthat follow special naming conventions\. These selections are then proposed automatically when you call the transaction\.

The following selection variants exist:

- General selection variants replace the standard selection screen of the transaction with a company\-specific selection variant
- User\-specific selection variants replace the company\-specific selection screen with a user\-specific selection screen The programs and transaction codes that you need to create selection variants are listed below:

**Single\-Level List Processing**

| Document | Program | Display | Change |
|---|---|---|---|
| [Order](109-order.md) | RIAUFK20 | IW39 | IW38 |
| [Work approval](112-work-approval.md) | RIWCWW02 | WCLA | WCL9 |
| [Work clearance application](114-work-clearance-application.md) | RIWCWA02 | WCL6 | WCL5 |
| [Application](122-lockouttagout.md) | RIWCWA02 | WCL8 | WCL7 |
| [Operational WCD](118-operational-wcd.md) | RIWCWD02 | WCL4 | WCL3 |
| [WCD template](117-wcd-template.md) | RIWCWD02 | WCL2 | WCL1 |

**Multilevel List Processing**

| Document | Program | Display | Change |
|---|---|---|---|
| Multilevel list | RIWC0010 | WCLB | WCLE |
| Filter: Order | RIAUFK20 | WCLB | |
| Filter: Work clearance application | RIWCWA02 | | |
| Filter: Work approval | RIWCWW02 | | |
| Filter: Operational WCD | RIWCWD02 | | |

**Assignments**

| Document | Program | Display |
|---|---|---|
| Order | RIAUFK20 | IW39 |
| Work approval | RIWCWW01 | WCTP |
| Work clearance application | RIWCWA01 | WCTQ |
| Application | RIWCWA01 | WCTS |
| Operational WCD | RIWCWD01 | WCTR |

**Selection of Work Clearance Documents for Importing Items**

| Document | Program | Display |
|---|---|---|
| Work clearance document | RIWCWI04 | XXXX |

**Selection of a Work Clearance Document for the List Comparison**

| Document | Program | Display |
|---|---|---|
| Work clearance document | RIWCWD02 | WCLB |

**Work Permit Management**

| Document | Program | Display | Change |
|---|---|---|---|
| Orders with work permits | RIWCWP01 | WCLP | WCLO |

**Lineup**

| Document | Program | Display | Change |
|---|---|---|---|
| [Lineup](119-lineup.md) | RIWCWV01 | WCLN | WCLM |
| [Lineup template](120-lineup-template.md) | RIWCWV01 | WCLJ | WCLI |
| [Operational lineup](121-operational-lineup.md) | RIWCWV01 | WCLL | WCLK |

## <a id="_Toc229173765"></a>Activities

For Work Clearance Management, you define selection variants in list processing under Go to  Variants  Save as Variant  \. Assign the following names as variant names:

- For general selection variants SAP\_TCODE\_<Transaction code>
- For user\-specific selection variants U\_<User Name> See also:

Working with Lists
