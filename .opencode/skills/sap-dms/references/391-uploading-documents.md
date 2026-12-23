# Uploading Documents
Source: https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/1317b7d3a93c4763a041b49532666fd7/85be762de8424293b737899f04845ea5.html?locale=en-US&version=2025.001

Use this procedure to upload documents from DMS to a collaboration.

## Prerequisites

- The customizing activities have been performed.
- To influence the functionality of filtering file types while uploading
  documents, the BAdI
  `CV\_BADI\_CPDC\_INT` is
  implemented.

## Context

Perform the following steps to upload documents from DMS to a collaboration in SAP Intelligent Product Design.

## Procedure

1. Use transaction `CV04N` or
   `CV03N` to search for the desired
   documents.
2. Enter the search criteria, and then choose Execute.
3. Select the required documents in the search results list.

   > **Note**
   >
   > You can upload documents of file size up to 1GB.
4. Navigate to the menu option **Extras** → **Upload to Collaboration**.
5. Enter the credentials to log on to the SAP Business Technology Platform (BTP).

   > **Note**
   >
   > If a different authentication mechanism has been configured in the
   > system, you may not be prompted to enter the credentials.
6. In the **Upload Documents to Collaboration** pop-up window,
   select the collaboration to which you want to upload the documents to.
7. To transfer only specific file types to the collaboration, select the file
   types in **File Formats to Filter**.
8. You can transfer documents in the following ways:
   - To transfer the documents immediately, enable the option **Transfer
     Immediately**.
   - To transfer the documents as a background job, disable the option
     **Transfer Immediately**.

     > **Note**
     >
     > In this scenario, a
     > background job is created. Use transaction
     > `SM39` to view the status of
     > the background job.
9. If you have selected a document structure to upload to a collaboration, enable
   the option **Copy Document Structure**.

   The field **Explosion Mode** is displayed.
10. Select an explosion mode. The explosion mode options are as described in the
    following table:

    | Option | Description |
    | --- | --- |
    | Load as Saved | Uploads the document structure as-is |
    | Load Latest Version | Uploads the latest version of all documents present in the document structure |
    | Load Latest Released Version | Uploads the latest released version of the document structure |
    | Load Latest Version in Structure | Uploads the highest available version of a document within the structure |

    > **Note**
    >
    > If no explosion mode is selected, by default, the **Load as
    > Saved** option is used.
11. Choose **OK**.
12. The messages are displayed in the **Display Log** pop-up
    window. Choose.

    The documents are uploaded to the selected collaboration, and are displayed
    in the **Shared Documents** section of the collaboration.
    The DIR is present as a folder in the collaboration, with the folder name
    being the document description. The originals of a DIR are present within
    the folder as files. The structure of a document is represented as
    subfolders within a folder.
