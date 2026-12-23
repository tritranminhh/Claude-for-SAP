# How to Create Documents
Source: https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/1317b7d3a93c4763a041b49532666fd7/efb31b562b5d612de10000000a441470.html?locale=en-US&version=2025.001

## Use

The following procedure explains how to create documents in the SAP Document Management Service,
Application Option. A Document Info Record (DIR) is created for every uploaded
document.

## Procedure

1. Select a DMS file repository.

   The file repository is displayed with its respective folder information as maintained in SAP S/4HANA.
2. Navigate to the required folder inside the public or private folder.

   > **Note**
   >
   > The private folder is displayed only if it exists for the user.
3. You can create documents in either of the following ways:

   1. Drag one or more files from your local system and drop them into the browser window.
   2. Alternatively, perform the following steps:

      - Click on **Create** → **Document** → **Upload File**.

        The **Upload File** dialog box is displayed.
      - Click on **Browse** and select one or more files that you want to upload.
      - Click **OK**.
   3. To create a document from a template:

      - Click on **Create** → **Document** → **From Template**.

        The list of templates is displayed in the **Create from Template** dialog box.

        > **Note**
        >
        > The templates refer to the document types defined in the Customizing in SAP S/4HANA.
      - Select a template and upload your file.
      - Click **OK**.

   The file is uploaded and a unique DIR number is created for it. The file name is stored as the DIR description in the SAP
   S/4HANA system.

## Result

A document with a unique DIR number is created. The new document is added to the document
structure in SAP S/4HANA. If you're not creating a document using a template, the
document type of the newly created document is based on the configuration maintained
in the following path: **Cross-Application Components** → **Document Management** → **Integration with SAP Document Center** → **Profile Settings for SAP Document Center**.
