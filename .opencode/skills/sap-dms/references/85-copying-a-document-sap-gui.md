# Copying a Document (SAP GUI)
Source: https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/1317b7d3a93c4763a041b49532666fd7/38e5e452aa13297ee10000000a44176d.html?locale=en-US&version=2025.001

## Prerequisites

The document that you want to use as a template for copying must already exist. You can use the following documents to copy from:

- The document that you want to copy from must exist.
- The document that you copy from must have the
  **same** document type as the one you want to create.

## Procedure

1. On the
   **Create document: Initial screen** enter the data for the document you want to create.

   See:
   [Creating a Document (SAP GUI)](83-creating-a-document-sap-gui.md)
2. In the
   **Copy from**box, enter the data for the source document.

   > **Note**
   >
   > If the source document has more than one version and you want to choose the version from a list, enter the special character \* in the
   > **Document version** field.

   - You see the
     **Document Versions** screen, showing a list of all the versions of the document.
   - Choose the version you want to copy from.

   The system checks the template, or source document. You will see one or several dialog boxes where you must decide which data you want to copy from the template, or source document.

   See also:
   [Creating a New Version](88-creating-a-new-version.md)

   You see the
   **Basic Data** screen of the document you are creating.
3. Process the document data, such as the following:

   - Data that was copied from the template or source documents, such as person responsible and data from the original application file
   - Data that is not copied, for example, document status
4. Save your document.

**See also:**
[Displaying the Sequence of Source Documents](86-displaying-the-sequence-of-source-documents.md)
