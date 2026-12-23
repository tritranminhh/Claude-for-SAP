# Changing a Revision Level
Source: https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/1317b7d3a93c4763a041b49532666fd7/b7f2eb52cccb9872e10000000a4450e5.html?locale=en-US&version=2025.001

## Context

> **Note**
>
> This topic is relevant only for document management (DM) on the SAP GUI. It is not relevant for DM on the PLM Web UI.

## Procedure

1. On the
   **Document Management** screen, choose
   **Environment** → **Engin. change mgmt.** → **Revision level** → **Document rev. level.**.

   You see the
   **Change Document Revision Level: Initial Screen**.
2. Enter the following data to identify the document: document number, document type, and document part.

   Confirm your entries.
3. You see an overview of all the versions with a revision level.
   - The upper section of the screen contains the document number, document type, and document part that identify the document.
   - In the
     **Revision level** dataset, you see which revision level has been assigned to the document versions. You also see the valid-from dates of the revision levels and the change numbers to which they refer.
   - You can sort the versions according to various criteria, such as date, change number, or revision level.
4. You can enter data in the
   **Revision level** field. You can overwrite the value.

   Please note the following:

   - Each revision level can be assigned only once per document.
   - Any value is allowed for external assignment.
   - Only revision levels that have been defined in Customizing for the
     **Document Management System** under
     **Control Data** → **Define revision levels** can be used for internal assignment. You can choose the revision level from the possible entries by double-clicking.
5. Save your changes.

   You see the initial screen again.
