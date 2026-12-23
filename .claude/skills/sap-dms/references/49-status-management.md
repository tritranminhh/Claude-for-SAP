# Status Management
Source: https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/1317b7d3a93c4763a041b49532666fd7/f100c053f89eb64ce10000000a174cb4.html?locale=en-US&version=2025.001

## Use

You can control the processing statuses of documents using status management.

- You can define several **statuses** that represent important processing statuses a processing cycle of a document.
- The processing cycle of a document can be represented in a **status network**. You construct this network by creating a relationship between the statuses for a document type (predecessor/successor relationship).

In each processing situation, the system determines the possible subsequent statuses of the current status. You can display and select these statuses using the possible entries function.

## Integration

Related application areas can read a status change, for example:

- SAP Business Workflow starts a workflow that distributes a task to selected employees when a certain processing status has been reached.
- The document is distributed to other systems via Application Link Enabling (ALE).
- When you release a document, you can define additional checks for certain SAP objects, such as special checks for Engineering Change Management.

Authorization object C\_DRAW\_STA (document status) controls authorizations for status processing (See: [Authorization Objects](25-authorization-objects-for-documents.md) ).

> **Note**
>
> You decide while defining a document type in Customizing **Document management** whether a change of data, such as changing the person responsible, causes a status change at the same time.

## Features

You can control the following functions according to the needs of your company:

|  |  |
| --- | --- |
| **Function** | **Description** |
| [Define Status](50-defining-statuses.md)**.** | You define a status for the important processing statuses of a document. |
| [Definition of a Status Network](51-definition-of-a-status-network.md) | Allows you to define and control the processing procedure of a document |
| [Status History in the Status Log](53-status-history.md) | Gives you a record of the statuses that a document has already had |
| [Document Release](54-release-status-of-documents.md) | Indicates a document as released for related work areas in the company |
| [Complete for Engineering Change Management](55-complete-for-engineering-change-management.md) | Indicates a document as released for engineering change management |
| [Audit for Original Application Files](56-content-versions-for-original-application-files.md) | Saves the original application files automatically |
| [Approval Using Digital Signatures](75-approval-using-digital-signatures.md) | Approval procedure for setting a status |
| [Additional Functions After a Status Change](58-overview-of-additional-functions-after-status-changes.md) | Various additional functions |
