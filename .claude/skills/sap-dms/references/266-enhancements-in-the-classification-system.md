# Enhancements in the Classification System
Source: https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/1317b7d3a93c4763a041b49532666fd7/d6e6e4535dd4414de10000000a174cb4.html?locale=en-US&version=2025.001

## Use

In order to optimize the business processes in the classification system, you can change some classification functions of the SAP System by using customer exits.

> **Note**
>
> **Example**
> If a user in characteristics maintenance has not maintained default values for finding objects, you can use enhancement CLCTMS01 **(Default values for finding objects)** to define default values in a table or add further values. The enhancement contains the function module EXIT\_SAPLCTMS\_001. This links to the include programZXCTMSU01. Enter your program code in this include.

**See also:**

[Enhancements to the SAP System in the Area of PDM](223-enhancements-to-the-sap-system-in-the-area-of-plm.md)

[Customer Exits](https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/1317b7d3a93c4763a041b49532666fd7/c81975cc43b111d1896f0000e8322d00.html?locale=en-US&version=2025.001)

## Prerequisites

When you use a function exit, you must create a company-specific include program that matches the programming logic of the function module.

## Features

The following is an overview of the enhancements supported in the classification system (development class CL).

|  |  |  |  |
| --- | --- | --- | --- |
| **Description** | **Enhancement** | **Function Modules** | **Include** |
| Default values for finding objects | CLCTMS01 | EXIT\_SAPLCTMS\_001 | ZXCTMSU01 |
| Check for same classification | CLCTMS02 | EXIT\_SAPLCTMS\_002 | ZXCTMSU02 |
| Change or predefine classification of an object | CLFM0001 | EXIT\_SAPLCLFM\_001 | ZXCLFU01 |
| Call before updating classification data | CLFM0002 | EXIT\_SAPLCLFM\_002 | ZXCLFU02 |
| Selection of objects for mass processing | CLMMD001 | EXIT\_SAPLCLMMD\_001 | ZXCLMMDU01 |
| Manipulation of the search result | CLSC0001 | EXIT\_SAPLCLSC\_001 | ZXCLSCU01 |
| Object dependencies in object search | CLCTMS03 | EXIT\_SAPLCTMS\_003 | ZXCTMSU03 |

The documentation on individual customer enhancements is in the SAP System with the enhancements themselves. To display the documentation on a customer enhancement:

1. Choose **Tools** → **ABAP Workbench** → **Utilities** → **Enhancements** → **Definition.**
2. Enter the technical name of the customer enhancement.
3. Select **Documentation** and choose **Display.**
