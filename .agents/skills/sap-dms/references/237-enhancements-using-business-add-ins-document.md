# Enhancements Using Business Add-Ins (Document)
Source: https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/1317b7d3a93c4763a041b49532666fd7/98e5e4535dd4414de10000000a174cb4.html?locale=en-US&version=2025.001

## Use

In order to optimize processes in your enterprise when processing documents, you can use Business Add-Ins to enhance the processing functions of the standard system.

**See also:**

[Enhancements to the SAP System in the Area of PLM](223-enhancements-to-the-sap-system-in-the-area-of-plm.md) and [Business Add-Ins](https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/1317b7d3a93c4763a041b49532666fd7/eea1d548892b11d295d60000e82de14a.html?locale=en-US&version=2025.001)

## Integration

The interfaces for the enhancement are defined in the coding of the standard SAP system and the call for the interface in the application program is programmed here. The enhancement is made up of an interface and a method.

> **Note**
>
> **Example**
> When you start a workstation application, you can call a Business Add-In with a method that controls how compressed original application files are reproduced.

## Prerequisites

You create an implementation for the Business Add-In you have chosen and enter the required enterprise-specific coding for each method.

## Features

The following overview shows the Business Add-Ins that are supported in document management (development class CV).

| Description | Business Add-In |
| --- | --- |
| Checking authorizations from document management | [DOCUMENT\_AUTH01](248-checking-authorization-from-the-document-management-systems.md) |
| Processing original application files | [DOCUMENT\_FILES01](249-processing-of-original-application-files.md) |
| General document processing | [DOCUMENT\_MAIN01](250-general-document-processing.md) |
| Status checks | [DOCUMENT\_STATUS01](252-status-checks.md) |
| Transporting original application files | [DOCUMENT\_STORAGE01](253-transport-of-original-application-files.md) |

**Business Add-Ins Not Documented in the SAP Library**

The following Business Add-Ins are new:

| Description | Business Add-In |
| --- | --- |
| Document exits and menu enhancements for PAI in CV01N, CV02N, CV03N | DOCUMENT\_MAN02 |
| Enhanced number checks | DOCUMENT\_NUMBER01 |
| Filter for DMS processes | DOCUMENT\_PROC01 |
| Enhancements for the DMS WEB scenarios | DOCUMENT\_WEB01 |
| Enhancements for Microsoft Office integration | DOCUMENT\_OFFINTEGR01 |
