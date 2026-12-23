# Processing a Reserved Document (SAP GUI)
Source: https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/1317b7d3a93c4763a041b49532666fd7/5fccea521fbfee2de10000000a423f68.html?locale=en-US&version=2025.001

## Prerequisites

You have reserved the document in at least one change master record.

## Procedure

1. Choose the (reserved) document you want to process.
2. Enter the document data on the initial screen, and confirm your entries.

   You see the
   **Reservations in Engin.Change Mgmt.** dialog box, which shows the change number(s) in which the document has already been reserved as a change object. In addition, you see the description(s) of the change number(s).
3. If the document is reserved for one or more change numbers, you can only enter one of these change numbers in your document info record.

   - Choose the change number. If you want to copy a change number to the
     **Change number** field (
     **Basic Data** screen) of your document info record, choose it.
   - If the dialog box only contains one change number, the system copies the change number when the data is released.
   - If you do not want to copy a change number now, choose
     **Cancel** in the
     **Reservations in Engin.Change Mgmt.** dialog box.
4. The
   **Basic Data** screen appears.
5. Save your document info record.
