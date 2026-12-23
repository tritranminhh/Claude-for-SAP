# Enhancements in the Area Engineering Change Management
Source: https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/1317b7d3a93c4763a041b49532666fd7/7023bd534f22b44ce10000000a174cb4.html?locale=en-US&version=2025.001

## Use

You can change some functions in the area of Engineering Change Management (ECH) with the use of Customer Exits in order to optimize your work processes.

> **Note**
>
> **Example**
> When the person responsible saves a change master record you may want to run self-defined checks to discover any discrepancies in the data and also to keep this data from being saved on the database. You create an enhancement project by using the enhancement PCCD0004 **(Check before saving a change number)**. The enhancement contains the function module EXIT\_SAPMC29C\_005. This exit refers to the include program ZXCCAU05. Enter the program code in the include program.

**See also:**

[Enhancements to the SAP System in the Area of PDM](223-enhancements-to-the-sap-system-in-the-area-of-plm.md) and [The SAP System Enhancement Concept](https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/1317b7d3a93c4763a041b49532666fd7/c81975cc43b111d1896f0000e8322d00.html?locale=en-US&version=2025.001)

## Prerequisites

When you use a function exit you must create an enterprise-specific include program that fits the program logic of the appropriate function module.

## Features

The following overview shows the enhancements that are supported for the customer exits in the area of Engineering Change Management (ECH) (development class CC).

**Enhancements for the Function Group XCCA**

|  |  |  |
| --- | --- | --- |
| **Description** | **Enhancement** | **Function Module** |
| Customer field in the change master | PCCD0001 | EXIT\_SAPMC29C\_001  EXIT\_SAPMC29C\_002 |
| Check of the values of parameter effectivity | PCCD0002 | EXIT\_SAPMC29C\_003 |
| Check when setting a system status | PCCD0003 | EXIT\_SAPMC29C\_004 |
| Check before setting the change number | PCCD0004 | EXIT\_SAPMC29C\_005 |
| Check at initial screen | PCCD0005 | EXIT\_SAPMC29C\_006 |

The documentation for the individual customer enhancements can be found in each of the enhancements itself in the SAP System. The following shows how to access the documentation for individual customer enhancements:

1. Go to **Tools** → **ABAP** → **Workbench** → **Help** → **Enhancements** → **Definition**.
2. Enter the name of the customer enhancement.
3. Highlight the **Documentation,** option and select **Display**.
