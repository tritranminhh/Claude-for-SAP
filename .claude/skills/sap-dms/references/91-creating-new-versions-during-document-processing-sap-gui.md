# Creating New Versions During Document Processing (SAP GUI)
Source: https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/1317b7d3a93c4763a041b49532666fd7/4274e452aa132a7ee10000000a44176d.html?locale=en-US&version=2025.001

## Prerequisites

You are processing a document, for example, on the
**Document data**tab page.

## Context

> **Note**
>
> This topic is relevant only for document management (DM) on the SAP GUI. It is not relevant for DM on the PLM Web UI.

## Procedure

1. Choose
   **Document** → **New version**.

   Depending on the document type, you may have to make an entry in the
   **Document version** field.

   **See:**
   [Document Version](36-document-version.md)

   The following overview displays the options for version assignment.

   | Settings for Version Assignment of Document Type | Activities |
   | --- | --- |
   | **Automatic** assignment | The system ignores each entry in the **Document version** field. The successor for the next highest version is automatically assigned (after the set version number increments). |
   | **No automatic** assignment | You see the **Create document: Initial Screen**. Enter the data for the new version. |
   | The **next free** version should be assigned for the highest existing version. | Enter the special character “\*” in the first part of the **Version** field. The system assigns the numbers according to the version number increments. |
2. Confirm your entries.

   The system checks the data of the source document. You may need to edit the data in the dialog box.

   **See:**
   [Creating a New Version](88-creating-a-new-version.md)
3. Process your document data.
4. Save the new version.
