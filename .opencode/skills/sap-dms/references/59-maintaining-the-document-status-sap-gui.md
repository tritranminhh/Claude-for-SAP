# Maintaining the Document Status (SAP GUI)
Source: https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/1317b7d3a93c4763a041b49532666fd7/fdd6e452aa13297ee10000000a44176d.html?locale=en-US&version=2025.001

## Prerequisites

In Customizing for
**Document Management**, you have defined at least one status for the document type of the document. If you want to control the order in which the system sets the status, you must create a status network. You make the settings in Customizing for
**Document Management** under
**Control data** → **Define document types** → **Define document status**.

## Procedure

1. Process the document in change mode.
2. Place the cursor in the
   **Document status** field on the
   **Basic Data** screen.
3. Display the possible entries (F4).

   You see the screen
   **Possible follow-up statuses for document type
   <Document type> with status
   <Status>.**

   You see all the possible follow-up statuses that can be set in the current processing status.
4. Place the cursor in the line of the status that you want to copy. The system copies the chosen status when you double-click.

   The
   **Document data**tab page appears.
5. Confirm the new document status.

   The system checks whether you are entitled to set this status for the chosen document type. If you are not entitled to do so, you see an error message.

   > **Note**
   >
   > The status you have just chosen may be defined as
   > **released**. The
   > **Released** indicator is displayed with the release date when you have saved.
6. You can also make a log entry. Whether a log entry is optional or required is dependent on the definition of the document status.
7. Save your document.

## Results

The newly set status is displayed in the
[status log](53-status-history.md). The complete status history can be displayed while processing.

It is possible that other activities are triggered because of status changes.

**See:**
[Overview of Additional Functions after Status Changes](58-overview-of-additional-functions-after-status-changes.md)
