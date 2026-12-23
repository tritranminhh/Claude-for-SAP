# Overview of Additional Functions after Status Changes
Source: https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/1317b7d3a93c4763a041b49532666fd7/04d3eb521c550275e10000000a44538d.html?locale=en-US&version=2025.001

## Use

You can link further activities to a status change to control and optimize the processing procedure in the related work areas of your company.

## Integration

The following additional functions are supported:

- Functions that are available in the standard system
- Functions that you can develop and integrate for a chosen document type according to your company’s requirements

## Prerequisites

You must fulfill different requirements for the different additional functions. For more information, see the table below.

## Features

This table lists activities that are performed automatically when you set a status.

| Function | When? | Notes |
| --- | --- | --- |
| Send **message** via message control  Note that this option is not available for document management on the PLM Web UI. | Save document info record | Settings in Customizing for **Document Management** under **Messages** |
| Perform **workflow task** from the Workflow Workbench | Save document info record | Settings in Customizing for **Document Management** under **Control Data** → **Define Document Types** then **Define Document Status** |
| Create **content version**  **See:**[Content Versions for Original Application Files](56-content-versions-for-original-application-files.md) | Set the status and later processing of the original application file |
| Execute **FORM routine** from a company-specific program | Set status or save document info record |
| [Approval Using Digital Signatures](75-approval-using-digital-signatures.md) | When setting the status that requires a digital signature |
| Assigning a **revision leve**  **See:**[Revision Level Assignment](284-revision-level-assignment.md) | Save released document info record | Settings in Customizing for **Document Management** under **Control Data** → **Define Document Types** |
