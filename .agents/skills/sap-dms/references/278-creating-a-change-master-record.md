# Creating a Change Master Record
Source: https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/1317b7d3a93c4763a041b49532666fd7/8a76c552a8524a4ee10000000a423f68.html?locale=en-US&version=2025.001

## Use

> **Note**
>
> This topic is relevant only for document management (DM) on the SAP GUI. It is not relevant for DM on the PLM Web UI.

## Procedure

1. On the
   **Basic data** screen of the document info record, enter the change number.

   When you confirm, the system sets the valid-from date from the change master record, provided that documents can be processed with reference to the change number.

   If the document is allocated to an alternative date in the change master record, the change is valid as of this alternative date rather than the valid-from date in the change master header.
2. Save your document info record.

**Additional Checks for an Engineering Change Order**

There are additional checks for an engineering change order.

- A change request must be approved and converted to a change order. If you are not entitled to do this, you see an error message.
  **System status: the change request has not been approved yet.**

  **See also:**

  [Change Processes Using an Engineering Change Request](288-engineering-change-requests-ecrs.md)
- If you set a status for the document which is complete in terms of engineering change management, the system checks the object management record in the change order.

  **See also:**

  [Checks for Document Release](54-release-status-of-documents.md)
