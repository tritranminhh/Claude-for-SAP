# Enhancements in Variant Configuration
Source: https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/1317b7d3a93c4763a041b49532666fd7/689bb9537cceb44ce10000000a174cb4.html?locale=en-US&version=2025.001

## Usage

In order to optimize the business processes in variant configuration, you can change some variant configuration functions of the SAP System by using customer exits.

> **Note**
>
> **Example**
> If a user works with very complex, multilevel configurations, you can control the level of detail shown for the configuration. You can use enhancement CCUX0800 to determine whether all assemblies are exploded or only the configurable assemblies. The enhancement contains function module EXIT\_SAPLCUKO\_002. The function module links to include program ZXCUCU05. Enter your program code in this include.

**See also:**

[Enhancements to the SAP Systems in the Area of PDM](223-enhancements-to-the-sap-system-in-the-area-of-plm.md)

[Customer Exits](https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/1317b7d3a93c4763a041b49532666fd7/c81975cc43b111d1896f0000e8322d00.html?locale=en-US&version=2025.001)

## Prerequisites

When you use a function exit you must create an enterprise-specific include program that fits the program logic of the appropriate function module.

## Key Features

The following is an overview of the enhancements supported in variant configuration (development class CU).

> **Caution**
>
> Constant additions are being made to customer enhancements for variant configuration and this documentation may not include all the possible enhancements. To see the most up-to-date list of enhancements call the F4 help for **Enhancements** and the **Development class** CU\* for **Infosystem**.

|  |  |  |  |
| --- | --- | --- | --- |
| **Description** | **Extension** | **Function Modules** | **Include** |
| Variant configuration:external APIs | CAVC0000 | EXIT\_SAPLCAVC\_CFG\_001EXIT\_SAPLCAVC\_INST\_001EXIT\_SAPLCAVC\_INST\_002 | ZXCAVCU01ZXCAVCU02ZXCAVCU03 |
| Customer-specific batch-input processing | CCUCEI0B | EXIT\_SAPLCEI0\_020 | ZXCEI0U12 |
| Processing of planning tables | CCUP0001 | EXIT\_SAPLCUD2\_800EXIT\_SAPLCUTS\_800 | ZXCUPU02ZXCUPU01 |
| Additional checks on configurations | CCUX0000 | EXIT\_SAPLCUKO\_001 | ZXCUCU02 |
| Functions for loading configurations | CCUX0001 | EXIT\_SAPLCUD0\_001EXIT\_SAPLCUXC\_001 | ZXCUCU01ZXCUCU03 |
| Reaction to conflict when finding an object for a class node | CCUX0002 | EXIT\_SAPLCUD0\_002 | ZXCUCU04 |
| Parameters for finding an object for a class node | CCUX0003 | EXIT\_SAPLCEIS\_001 | ZXCUCU17 |
| Postprocessing of configuration with object dependencies | CCUX0004 | EXIT\_SAPLCUKO\_003 | ZXCUCU07 |
| Transfer of item category after material variant matching | CCUX0005 | EXIT\_SAPLCEB1\_001 | ZXCUCU10 |
| Fixing an order BOM | CCUX0006 | EXIT\_SAPLCUKO\_007 | ZXCUCU13 |
| Definition of the BOM category for instantiation | CCUX0007 | EXIT\_SAPLCEB1\_002 | ZXCUCU14 |
| No BOM explosion for externally procured components | CCUX0008 | EXIT\_SAPLCUKO\_008 | ZXCUCU15 |
| Synchronization of initialization of variant configuration | CCUX0100 | EXIT\_SAPLCUD0\_003 | ZXCUIU01 |
| Configuration: Additional processing for changing variant table contents | CCUX0510 | EXIT\_SAPLCUD3\_001 | ZXCUTU02 |
| Effectivity date for order BOM | CCUXDATE | EXIT\_SAPLCASL\_002 | ZXCUC1U03 |
| Control of the level of detail in multilevel configurations | CCUX0800 | EXIT\_SAPLCUKO\_002 | ZXCUCU05 |
| Explosion date for result-oriented order BOMs | CCUXDATU | EXIT\_SAPLCASL\_001 | ZXCUC1U01 |
| Maintenance of additional data for instantiation | CCUXIACD | EXIT\_SAPLCEB1\_100 | ZXCUC1U02 |
| Effectivity date for order BOM | CCUXDATE | EXIT\_SAPLCASL\_002 | ZXCUC1U03 |
| Modification for external number assignment for instantiation | CCUXINST | EXIT\_SAPLCUKO\_004 | ZXCUCU09 |
| Find material variants with the same value assignment | CCUCEI0V | EXIT\_SAPLCEI0\_023 | ZXCI0U15 |
| Assigned values file and object characteristics | CCUCEI0A | EXIT\_SAPLCEI0\_021 | ZXCEI0U13 |
| Change F4 help for characteristics in configuration | CCUCEI0H | EXIT\_SAPLCEI0\_022 | ZXCEI0U14 |
| Object types for finding objects for class nodes | CCUXOBTY | EXIT\_SAPLCEIS\_002 | ZXCUCU19 |
| Definition of the BOM status for instantiated materials | CCUXSTAT | EXIT\_SAPLCEB1\_003 | ZXCUCU16 |
| Multilevel configuration with material variants | CCUXMVAR | EXIT\_SAPLCUKO\_009 | ZXCUCU20 |
| Component quantity for set development | CCUXSETQ | EXIT\_SAPLCUKO\_010 | ZXCUC2U01 |
| Availability of customer functions in the configuration editor | CEI00000 | EXIT\_SAPLCEI0\_010 through EXIT\_SAPLCEI0\_019 | ZXCEI0U01ZXCEI0U02ZXCEI0U03 |
| Configuration: determine superior material | CUBX0001 | EXIT\_SAPLCUBX\_001EXIT\_SAPLCUBX\_002EXIT\_SAPLM60P\_003 | ZXCUBXU01ZXCUBXU02ZX60PU03 |
| Additional logic deleting classification data from the LO-VC view | CUCPDELE | EXIT\_SAPLCLDL\_002EXIT\_SAPLCUCP\_003EXIT\_SAPLCUCP\_004EXIT\_SAPLCUCP\_005 | ZXCUCPU01 ZXCUCPU02ZXCUCPU03 ZXCUCPU04 |
| Additional logic deleting classification data from the LO-VC view CBASE | CUCPDEL1 | EXIT\_SAPLCUCP\_006EXIT\_SAPLCUCP\_007EXIT\_SAPLCUCP\_008 | ZXCUCPU05ZXCUCPU06ZXCUCPU07 |

The documentation on individual customer enhancements is in the SAP System with the enhancements themselves. To display the documentation on a customer enhancement:

1. Choose **Tools** → **ABAP Workbench** → **Utilities** → **Enhancements** → **Definition.**
2. Enter the technical name of the customer enhancement.
3. Choose **Documentation** and **Display.**

**See also:**

[Specifying Enhancements in the Configuration Editor](https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/1317b7d3a93c4763a041b49532666fd7/7462b6531de6b64ce10000000a174cb4.html?locale=en-US&version=2025.001)
