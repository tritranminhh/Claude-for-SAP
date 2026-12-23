# Enhancements using Customer Exits (Document)
Source: https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/1317b7d3a93c4763a041b49532666fd7/7ee5e4535dd4414de10000000a174cb4.html?locale=en-US&version=2025.001

## Usage

In order to optimize the business processes in document distribution, you can change some functions of the SAP System by using Customer Exits. You can, for example, add additional authorization checks.

**See also:**

[Enhancements to the SAP Systems in the Area of PDM](223-enhancements-to-the-sap-system-in-the-area-of-plm.md)

## Prequisites

When you use a function exit you must create an enterprise-specific include program that fits the program logic of the appropriate function module.

> **Note**
>
> **Example**
> You want to determine the original application files for a distribution order. You create an enhancement project where you use the enhancement CVDI0003 (**Determine original application files**). The enhancement contains the function module for the required function (for example, EXIT\_SAPLCVV1\_003). The function module branches to the include program zxcvv5u02. You use this include program to program your specific functional requirements.

## Key Features

The tables below show the enhancements for customer exits used in document distribution (development class CVDI).

| Usage | Extension | Function Module |
| --- | --- | --- |
| Save recipient list | CVDI0001 | [EXIT\_SAPLCVV1\_001](226-saving-recipient-lists-exit-saplcvv1-001.md) |
| Modify initial values for screen 100 | CVDI0002 | [EXIT\_SAPLCVV1\_002](228-screen-recipient-lists-exit-saplcvv1-002.md) |
| Determine original application file | CVDI0003 | [EXIT\_SAPLCVV1\_003](229-determine-original-application-file-exit-saplcvv1-003.md) |
| Determine document part and version of a document | CVDI0004 | [EXIT\_SAPLCVV1\_004](230-document-part-and-version-exit-saplcvv1-004.md) |
| Create distribution order | CVDI0005 | EXIT\_SAPLCVV2\_001 |

| Usage | Extension | Function Module |
| --- | --- | --- |
| Create distribution order | CVDI0005 | [EXIT\_SAPLCVV2\_001](230-document-part-and-version-exit-saplcvv1-004.md) |
| Check part order | CVDI0006 | [EXIT\_SAPLCVV2\_002](231-create-distribution-order-exit-saplcvv2-001.md) |
| Create initial order | CVDI0007 | [EXIT\_SAPLCVV2\_003](232-check-part-order-exit-saplcvv2-002.md) |

| Usage | Extension | Function Module |
| --- | --- | --- |
| Determine context | CVDI0008 | [EXIT\_SAPLCVV5\_001](234-determine-context-exit-saplcvv5-001.md) |

| Usage | Extension | Function Module |
| --- | --- | --- |
| ITS access | CVDI0009 | [EXIT\_SAPLCVVW\_001](235-its-access-exit-saplcvvw-001.md) |
