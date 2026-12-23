# Enhancements Using Customer Exits (BOMs)
Source: https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/1317b7d3a93c4763a041b49532666fd7/e504c453f57eb44ce10000000a174cb4.html?locale=en-US&version=2025.001

## Use

In order to optimize the BOM processing processes in your business, you can change some functions of the SAP System in **BOMs** by using Customer Exits.

> **Note**
>
> **Example**
> If an administrator enters a new item in a BOM, you want the system, for example, to automatically check whether the material entered is allowed in this BOM. You create an enhancement project where you use the enhancement PCSD0005 **(component check for material items)**. The enhancement contains the function module EXIT\_SAPLCSDI\_006. This links to the include programZXCSAU10. Enter your program code into this include.

**See also:**

[Enhancements of the SAP System in the Area of PDM](223-enhancements-to-the-sap-system-in-the-area-of-plm.md) and [Customer Exits](https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/1317b7d3a93c4763a041b49532666fd7/c81975cc43b111d1896f0000e8322d00.html?locale=en-US&version=2025.001)

## Prerequisites

When you use a function exit, you must create a company-specific include program that matches the programming logic of the function module.

## Features

The tables below show the enhancements for customer exits used in BOMs (development class CS).

**Enhancements for Function Group XCSA**

|  |  |  |
| --- | --- | --- |
| **Description** | **Enhancement** | **Function Modules** |
| Enhance maintenance of material BOMs | PCSD0001 | EXIT\_SAPLCSDI\_001 |
| Customer fields in item | PCSD0002 | EXIT\_SAPLCSDI\_002  EXIT\_SAPLCSDI\_003 |
| Customer fields in header | PCSD0003 | EXIT\_SAPLCSDI\_004  EXIT\_SAPLCSDI\_005 |
| BOM comparison | PCSD0004 | EXIT\_RCS14001\_001  EXIT\_RCS14001\_002  EXIT\_RCS14001\_003 |
| Component check for material items | PCSD0005 | EXIT\_SAPLCSDI\_006 |
| Mass Changes | PCSD0006 | EXIT\_SAPMC29M\_001 |
| Check on the changes to BOM header | PCSD0007 | EXIT\_SAPLCSDI\_007 |
| WBS BOM: Customer-specific explosion during create | PCSD0008 | EXIT\_SAPLCSWB\_001 |
| Determine standard URL for BOM browser | PCSD0009 | EXIT\_SAPLCSSO\_001 |
| BOM browser: Determine Explosion Date | PCSD0010 | EXIT\_SAPLCSSO\_002 |
| Knowledge Based Order BOM: Parallel Updates | PCSD0011 | EXIT\_SAPLCSSF\_001 |
| Customer material number/material type during material exchange | PCSD0012 | EXIT\_SAPLCSME\_001 |
| Customer specific processing of an explosion for the BOM browser | PCSD0013 | EXIT\_SAPLCSSO\_003 |

You can find the documentation for the individual customer enhancements in the appropriate enhancement in the SAP System. To display the documentation for the individual customer enhancements you:

1. Choose **Tools** → **ABAP Workbench** → **Utilities** → **Enhancements** → **Definition.**
2. Enter the name of the customer enhancement.
3. Select **Documentation,** and click on **Display**.
