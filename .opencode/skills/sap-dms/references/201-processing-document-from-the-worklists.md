# Processing Document from the Worklists
Source: https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/1317b7d3a93c4763a041b49532666fd7/f1e5e4535dd4414de10000000a174cb4.html?locale=en-US&version=2025.001

## Use

Sometimes you need to determine which documents you want to process with more than one using the find function more than once. Perhaps you need to execute find functions more than once with different search criteria. A document list appears after each execution. You can process individual or all documents from the find results list. Worklists allow you to process related documents from different document lists.

> **Note**
>
> The worklist is saved temporarily. It is deleted when you call
> **Document** → **Find**
> again.

## Prerequisites

You must start find functions with different search functions.

## Procedure

1. Choose
   **Document** → **Find**
.
2. Enter your search criteria and choose
   **Execute**
.
3. **See:**
   [Finding a Document using Document Data](187-finding-documents-using-document-data.md)

   You see the
   **Document List According to Selection**
   screen.
4. Select the documents you want to process and choose
   **(Fill worklist)**
.
5. The system copies your selected documents to the worklist. The function
   **Worklist**
   is now active in the function bar.

   You can display the contents of the worklist by selecting
   **Worklist**
. You can return to the document list by selecting
   **(Back)**
.
6. You finish processing the document list after copying the data that you require into the worklist.
7. Select
   **(Back).**
   The
   **Find document: Selection criteria**
   screen reappears.
8. Enter the new selection criteria and start the find function again.
9. The
   **Document List According to Selection**
   screen reappears. The temporary worklist still exists and the function
   **worklist**
   is active.
10. Select the documents you want to process and choose
    **(Fill worklist)**
.

The system adds the selected documents into the existing worklist.

## Result

You can carry out functions and process one or more documents after you have set up the worklist.

See:
[Changing a Document from the Document List](199-processing-documents-from-document-lists.md)
