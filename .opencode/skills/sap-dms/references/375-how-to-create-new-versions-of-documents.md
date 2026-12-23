# How to Create New Versions of Documents
Source: https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/1317b7d3a93c4763a041b49532666fd7/a4952a00ba114b1db805a3b03956eb2d.html?locale=en-US&version=2025.001

## Use

The following procedure explains how to create new major versions of documents in the SAP
Document Management Service, Application Option.

## Procedure

1. Select a DMS file repository.

   The file repository is displayed with its respective folder information as maintained in SAP S/4HANA.
2. Navigate to the required folder inside the Public or Private folder.

   > **Note**
   >
   > The private folder is displayed only if it exists for the user.
3. Select the document for which you want to create a new version and click on **Manage Document** → **New Version**.

   A new major version of the document is created. The **Document Version** is incremented by 1. The file name is renamed with
   the version number.

   > **Note**
   >
   > While checking-out and checking-in documents, a new minor version of the document is created depending on the
   > configuration. You can view and download the older document versions by clicking on the **Properties**
   > icon (i).

## Result

The version information of the document is modified accordingly in SAP S/4HANA.
