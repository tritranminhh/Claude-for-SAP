# Status
Source: https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/1317b7d3a93c4763a041b49532666fd7/212a1f53cd069354e10000000a4450e5.html?locale=en-US&version=2025.001

## Use

The **Status** tab page shows the current status of the document, as well as the status history. You can change the status on this tab page.

> **Note**
>
> You can also change the status on the **General Data** tab page (see [General Data](12-general-data.md)).

## Features

**Status and Status Network**

The document status describes the maturity level of a document. The editor of a document can determine and edit the status fields, provided he or she has the required authorization. Each document type can have its own status network, which consists of individual document statuses. In addition, the system can perform certain actions for each status, for example, the system can trigger an automated conversion process when the status of the document changes.

**Status Type**

We differentiate between the document status and the status type: The document status describes the current phase of document processing, and the status type describes the technical features of a status. You can assign a status type to each status when you define the document type. The following are key examples:

- **Original processing status** (O): If a document has a status of this type, the user currently processing the document is the only user who is allowed to modify the document. Depending on how the status network has been set up, it may be necessary to change the status to allow a different user to process the document.
- **Locked status** (L): If a document has a status of this type, the document can no longer be modified, except for object links.

When you create a document, the system automatically sets a status of the type **Primary status** (P) or **Initial status** (I), depending on how the status network has been set up in Customizing.

Note that status types are independent of the authorization concept.

Depending on your Customizing settings, the document status also shows whether the document can be modified, for example, as follows:

- If a document has a status for which the **Release Status** checkbox is selected, in most cases this is a status of the type **Locked status**. This means that the document can no longer be modified.
- If a document is being processed by a particular user (that is, the original is checked out), and the status of the document is of the type **Original processing status**, the document cannot be accessed by a different user.

**Status History**

The status history is displayed on the **Status** tab page. This shows which activities have been performed for the document.

**Consistency Checks**

When you change the status of a document, the system checks Customizing to determine whether the status change is allowed. The system can check if the following applies:

- Original is checked in
- Certain activities have been completed (such as setting object links)
- Different user is currently processing the document
- Authorization is available

## Activities

On the **Status** tab page, the system displays the current status and the next possible status of the document. You change the status by choosing **Assign Selected Status** or by selecting the required status from the dropdown box if multiple target statuses are available. The system assigns the status when you save the document, provided the status change is allowed. Note that you can export the status history to Microsoft Excel by choosing **Export**.

## More Information

[Definition of a Status Network](51-definition-of-a-status-network.md)
