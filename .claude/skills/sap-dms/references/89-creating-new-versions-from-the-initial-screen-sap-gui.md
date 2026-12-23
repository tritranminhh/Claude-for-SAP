# Creating New Versions from the Initial Screen (SAP GUI)
Source: https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/1317b7d3a93c4763a041b49532666fd7/2373e452aa132a7ee10000000a44176d.html?locale=en-US&version=2025.001

## Prerequisites

You are on one of the following screens:

- **Create Document: Initial Screen**
- **Change Document: Initial Screen**
- **Display Document: Initial Screen**

## Procedure

1. Choose
   **Document** → **New version**
2. Enter the following data:
   - **Document number**
   - **Document Type**
   - **Document part**
3. Enter the document version

   Depending on the setting for version assignment of the document type, you may have to make an entry.
   **See:**
   [Document Version](36-document-version.md)

   The following overview displays the options for version assignment.

   | Settings for Version Assignment of Document Type | Activities |
   | --- | --- |
   | **Automatic** assignment | The system ignores each entry in field **Document version**. The successor for the next highest version is automatically assigned (after the version number increments are set). |
   | **No automatic** assignment | You see the **Create document: Initial Screen**. Enter the data for the new version. |
   | The **next free** Version should be assigned for the highest existing version. | Enter the special character “\*” in the first part of the field **Version**. The system assigns the numbers according to the version number increments. |
4. Confirm your entries.

   The system checks the data of the source document. You may need to edit the data in the dialog box.

   **See:**
   [Creating a New Version](88-creating-a-new-version.md)
5. The system displays the
   **New Version** dialog box.

   This informs you that the immediately previous version of the DIR has been used as the template for the new version. Note that even if more than one version of the DIR already exists, you cannot select the template DIR for the new version.
6. Edit the basic data.
7. Save the new version.
