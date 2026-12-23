# Marking Documents for Deletion (PLM Web UI)
Source: https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/1317b7d3a93c4763a041b49532666fd7/016803536f5aee2de10000000a423f68.html?locale=en-US&version=2025.001

## Prerequisites

- You are authorized to set the deletion indicator for the relevant document type (see
  [Authorization Objects for Documents](25-authorization-objects-for-documents.md)).
- The document is
  **not** used in
  **any** bills of material.

## Context

You can use the deletion indicator to control that documents are deleted after the next archiving run.

## Procedure

1. On the
   **General Data** tab page, select the
   **Marked for Deletion** checkbox.
2. The system checks the links to other SAP objects.

   Note the following:

   - If the document is used in a bill of material, the system issues an error message. You cannot select the checkbox.
   - If the document is linked to other SAP objects via object links, you can select the checkbox.

     > **Note**
     >
     > A document that has been marked for deletion can still be entered as a superior document.

## Results

To delete the documents physically from the database, you must run the program
`MCDOKDEL` using the ABAP/4 editor. This program deletes all documents of a selected document type that are marked for deletion.
