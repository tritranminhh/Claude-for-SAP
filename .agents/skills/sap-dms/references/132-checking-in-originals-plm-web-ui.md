# Checking In Originals (PLM Web UI)
Source: https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/1317b7d3a93c4763a041b49532666fd7/d6b20e53aa16b40ce10000000a44176d.html?locale=en-US&version=2025.001

## Use

After you have added an original to a document, you must check in the original so that it is stored in a secure storage area.

For more information, see
[Storage of Data in Storage Systems Using the Knowledge Provider](131-storage-of-data-in-storage-systems-using-the-knowledge-provi.md).

> **Note**
>
> The lock icon is open for the following originals:
> - Originals that are to be checked in for the first time
> - Originals that have already been checked in, but have been checked out to the local system for changing.

The
**Check-In** menu has two additional options
**Check In As** and
**Check In as New Version**. For more information, see
[Creating Content Versions Manually](113-creating-content-versions-manually.md) and
[Using the Check-In As Function (PLM Web UI)](133-using-the-check-in-as-function-plm-web-ui.md).

## Prerequisites

- You have added the original to the document (see
  [Adding Originals](129-adding-originals.md)).
- You have set up profiles so that the system can automatically define the paths of the local working directories. You define profiles in Customizing for
  **Logistics - General** under
  **Product Lifecycle Management (PLM)** → **Document Management** → **General Data** → **Define Profile** (see also
  [Default Values for Original Application Files](147-default-values-for-original-application-files.md)).
- You have made the settings described in
  [Storage of Data in Storage Systems Using the Knowledge Provider](131-storage-of-data-in-storage-systems-using-the-knowledge-provi.md).

## Procedure

1. Open a document on the PLM Web UI in create or change mode.
2. On the
   **Originals Processing** tab page or in the
   **Originals** screen area of the
   **General Data** tab page, select the original in the table and choose
   **Check In** → **Check In**.
3. Choose a storage category and confirm your entries.
4. Save the document.

   The physical transfer of the file takes place when you save the document. The system determines the storage system from the system settings.

   When the system has transferred the original application file to the storage category, the lock icons closes automatically.

> **Note**
>
> You can automate the check-in based on the document status. You make the required settings when you define the status network in the
> **Define Document Types** Customizing activity. Automated check-in is achieved by a combination of the original processing status and the check-in status.
