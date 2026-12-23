# How to Copy Documents from a Source Folder to a Target Folder
Source: https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/1317b7d3a93c4763a041b49532666fd7/53b61b56c876410ee10000000a441470.html?locale=en-US&version=2025.001

## Use

The following procedure explains how to copy documents from a source folder to a
target folder in the SAP Document Management Service, Application Option. In this
case, a copy of the document is created in the target folder and a new Document Info
Record (DIR) is created for it. You cannot copy folders from a source folder to
target folder.

## Procedure

1. Select a DMS file repository.

   The file repository is displayed with its respective folder information as maintained in SAP S/4HANA.
2. Navigate to the required source folder inside the Public or Private folder.

   > **Note**
   >
   > The private folder is displayed only if it exists for the user.
3. Select the document that you want to copy.
4. Click **Copy**.

   The **Copy** dialog box is displayed where you can select the target
   folder.
5. Select the target folder and click **Copy Here**.

   The document is copied to the target folder.

## Result

You have copied a file from a source folder to a target folder. A new
DIR number is created for the copied file in the target folder. The document structure
is modified accordingly in SAP S/4HANA.
