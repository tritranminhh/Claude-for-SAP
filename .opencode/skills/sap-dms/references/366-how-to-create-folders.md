# How to Create Folders
Source: https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/1317b7d3a93c4763a041b49532666fd7/8cbd1b56d0698809e10000000a441470.html?locale=en-US&version=2025.001

## Use

The following procedure explains how to create folders in the SAP Document Management Service,
Application Option. A Document Info Record (DIR) is created for every new
folder.

## Procedure

1. Select a DMS repository.

   The file repository is displayed with its respective folder information as maintained in SAP S/4HANA.
2. Navigate to the required folder inside the public or private folder and click **Create** → **Folder**.

   > **Note**
   >
   > The private folder is displayed only if it exists for the user.

   The **Create Folder** dialog box is displayed.
3. Enter the name of the folder and click **Save**.

   A folder with the specified folder name is created. A DIR is created for the newly created folder. The folder name is
   stored as the DIR description in the SAP S/4HANA system.

## Result

A folder with a unique DIR number is created. The new folder is added to the document structure
in SAP S/4HANA. The storage category and document type of the newly created folder
is based on the configuration maintained in the following path: **Cross-Application Components** → **Document Management** → **Integration with SAP Document Center** → **Profile Settings for SAP Document Center**.
