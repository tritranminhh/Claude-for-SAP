# Maintaining the Document Status (PLM Web UI)
Source: https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/1317b7d3a93c4763a041b49532666fd7/cc47fb52077f9b72e10000000a4450e5.html?locale=en-US&version=2025.001

## Prerequisites

In Customizing for **Document Management**, you have defined at least one status for the document type of the document. If you want to control the order in which the system sets the status, you must create a status network. You make the settings in Customizing for **Document Management** under **Control Data** → **Define Document Types** and then **Define Document Status**.

## Procedure

1. Process the document in change mode.
2. Place the cursor in the **Document Status** field on the **General Data**tab page.
3. Display the possible entries (F4).

   You see the dialog box **All Values: Status of a Document (Language-Dependent).** You see all possible follow-up statuses that can be set in the current processing status.
4. Select the required status.
5. Confirm the new document status by saving the document.

   The system checks whether you are authorized to set this status for the chosen document type. If you are not authorized, the system displays an error message.

   > **Note**
   >
   > The status that you select may be defined as **Released**. After you have saved the document, the **Released** indicator is displayed with the release date.
6. If required, enter a log entry.

   The definition of the document status determines whether a log entry is optional or required.
7. Save your document.

## Results

The newly set status is displayed in the status history (see [Status History](53-status-history.md)). The complete status history can be displayed while processing.

The status change may trigger other activities. For more information, see [Overview of Additional Functions after Status Changes](58-overview-of-additional-functions-after-status-changes.md).
