# Downloading Documents
Source: https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/1317b7d3a93c4763a041b49532666fd7/ac910f91017a46348545e72621615ec4.html?locale=en-US&version=2025.001

Use this procedure to download documents from a collaboration to DMS.

## Context

Perform the following steps to download documents from a collaboration in SAP Intelligent Product Design to DMS.

## Procedure

1. Use transaction `IPDC\_SYNC`.
2. Enter the credentials to log on to SAP Business Technology Platform (BTP).

   > **Note**
   >
   > If a different authentication mechanism has been configured in the system, you may not
   > be prompted to enter the credentials.
3. Select a collaboration.
4. Choose.

   The table lists the folders and documents present in the collaboration in a
   hierarchy. The details are as mentioned in the following table:

   | Table Column | Description | Note |
   | --- | --- | --- |
   | Collaboration Folder/Document | The icon displays whether it is a folder or a document in the collaboration |  |
   | Name | Name of the folder or document |  |
   | Document Number | Displays the document number in DMS | Document number is the main part of a document key that is used to identify the document. |
   | Document Type | Displays the document type in DMS |  |
   | Document part | Displays the document part in DMS |  |
   | Document version | Displays the version of the document in DMS |  |
   | Status in Collaboration | Displays the status of the folder or document in the collaboration. | The following statuses are available:  - **Created in collaboration** - This status is displayed when the   file or folder was created in the   collaboration. - **Modified in collaboration** - This status is displayed when the   file or folder that was uploaded from DMS was   modified by a user in the collaboration. - **Not modified in collaboration** - This status is displayed when   the file or folder uploaded from DMS was not   modified in the collaboration. |
   | Created By | The user ID of the user who created the folder or document |  |
   | Changed By | The user ID of the user who last changed the folder or document |  |
   | Changed On | The timestamp of the folder or document when it was last changed |  |

   > **Note**
   >
   > If the document is present only in the collaboration, and has not yet been created or
   > present in the system, the fields **Document Number**,
   > **Document Type**, **Document
   > Part**, and **Document Version** are
   > empty.
5. To download the folder or document from the collaboration into DMS, the following options
   are available:

   | Menu Option | Description |
   | --- | --- |
   | **Document** → **Create New Document** | Creates a new DIR in DMS for the first time |
   | **Document** → **Create New Document Version** | Creates a DIR with a new version in DMS |
   | **Document** → **Update Document** | Updates the DIR in DMS with the delta changes that were made to it in the collaboration |
   | **Document** → **View Document** | Allows you to view the DIR in DMS |
   | **Document Structure** → **Create/Update Doc. Structure** | Creates or updates a document structure in DMS |
   | **Document Structure** → **View Document Structure** | Allows you to view the document structure in DMS |
6. The menu options are explained in the following steps:
   - Perform the following steps to create a new DIR in DMS:

     1. Select the required folders.
     2. Choose the menu option **Document** → **Create New Document**

        > **Restriction**
        >
        > If the collaboration contains only files,
        > and no folders, you cannot create the document info records in
        > DMS.
     3. Enter the document type, and then choose
        **Continue**.
     4. The messages are displayed in the **Display
        Log** pop-up window. Choose.
   - Perform the following steps to create a new DIR version in DMS for the
     selected document:

     1. Select the required folders.
     2. Choose **Document** → **Create New Document Version**
     3. The messages are displayed in the **Display
        Log** pop-up window. Choose.
   - Perform the following steps to update a DIR in DMS:

     1. Select the required folders.
     2. Choose **Document** → **Update Document**
     3. The messages are displayed in the **Display
        Log** pop-up window. Choose.
   - Perform the following steps to view a DIR in DMS:

     1. Select the required folder.
     2. Choose **Document** → **View Document**

        > **Note**
        >
        > **Tip**
        > You can also double-click the required folder to
        > view the DIR.
   - Perform the following steps to create or update a document structure in
     DMS:

     1. Select the required folders.
     2. Choose **Document Structure** → **Create/Update Doc. Structure**
     3. The messages are displayed in the **Display
        Log** pop-up window. Choose.
   - Perform the following steps to view a document structure in DMS:

     1. Select the required folder.
     2. Choose **Document Structure** → **View Document Structure**
   - To refresh the list of folders and files in DMS, choose **Refresh**.

     If any changes were made in the collaboration during this time, the
     changes reflect in the table after a refresh.
