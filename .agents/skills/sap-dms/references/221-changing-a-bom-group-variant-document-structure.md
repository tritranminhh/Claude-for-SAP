# Changing a BOM Group (Variant Document Structure)
Source: https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/1317b7d3a93c4763a041b49532666fd7/dbe7e4535dd4414de10000000a174cb4.html?locale=en-US&version=2025.001

## Prerequisites

You are processing a document info record that has a document structure or BOM group.

## Procedure

1. On the **Basic data** screen, choose **Environment** → **Document structure** → **BOM group Change.**
2. You see the Change BOM Group: Initial Screen.
3. Enter data to identify the BOM group.
4. To do this, enter either the BOM group **or** the fields of the document key.
5. Enter data to describe the validity of the document structure, if required.
6. If you enter a change number, the change master must allow the processing of document structures.

   If the change number identifies an engineering change request, your document structure must be defined as a change object, and the change request must have been approved and converted to an engineering change order.
7. Confirm your entries.
8. You see the **Summarized BOM**.
9. This overview shows a list of all the items of the BOM group, including the component quantities. The list of alternatives contains all the variants in the BOM group. In each item block, the system marks the variants in which the item concerned is used.

   – Displaying all the item data

   Select the item(s) and choose **Complete item data**. You see the **General item data**. From here, you can call the other detail screens.

   – Displaying variants

   To do this, call up the **Summarized BOM** screen and choose **Var.Overvw**.

   – Changing the component quantity

   To do this, call up the **Summarized BOM** screen. Please note that this change affects **all** the variants where the item is used.

   If you want to enter a different component quantity for a specific variant, you must recreate the component with the new quantity and allocate it to the variant concerned.

   On the **Summarized BOM** screen, the allocation of the item to a variant is only displayed. If you also want to use the item in another variant or delete it from one or several variants, change the allocation of the item to the variant concerned on the **Item in Variant(s)** screen.
10. **Changing the allocation of an item to a variant**
11. Select the item on the **Summarized BOM** screen and choose **Item variants.**

    You see the **Item in Variant(s)** screen, containing a list of all the variants in the BOM group. You can set the allocation indicators here. The system copies the allocation to the **Summarized BOM** screen.
12. **Adding new items**
13. To do this, call up the **Summarized BOM** screen and choose **New items**.

    You see the **New Document Items** screen, on which you enter the fields of the document key as well as the quantity. When you create the item, you immediately assign it to a variant on the **Summarized BOM** screen.
14. **Deleting an item**
15. Select the item on the **Summarized BOM** screen and choose **Delete item.**
16. Save your changes to the BOM group (variant document structure).
