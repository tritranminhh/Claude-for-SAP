# Checking an Original Application File into an Archive
Source: https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/1317b7d3a93c4763a041b49532666fd7/f87ae9521200b167e10000000a441470.html?locale=en-US&version=2025.001

## Use

The archive is a
[Secure Storage Area](134-storage-in-secure-areas-of-document-management.md) that the original files are transported to via the
**SAP ArchiveLink** interface. The archiving process takes place on a special archive server.

If you control how a document is processed using an approval procedure (
[digital signature](75-approval-using-digital-signatures.md)), you must store the original application files in either a vault or archive before the digital signature is set.

## Integration

You use **SAP ArchiveLink** as a communication interface between the Document
Management and the archiving systems. You can display the archived data using the SAP
ArchiveLink viewer.

## Prerequisites

When checking in
**without** using the Knowledge Provider you can only check original application files into an archive that is managed by DMS and the SAP ArchiveLink interface.

In Customizing of
**Document Management** you must therefore in this case
**not** set the indicator
**Storage using the Knowledge Provider**. You have made the required setting under
**Control data** → **Define document types.**

You can only archive an original file if you have maintained a storage location (server or frontend computer) in the document info record.

You need to define the following settings in Customizing for the **Document
Management**:

- Define the data carrier type
  **Archive** under
  **General data** → **Define Data Carriers** → **Define data carrier type "archive"**.
- For each workstation application (for example, Microsoft Word), define the archive where the original application files are to be stored, under
  **General data** → **Define workstation applications**.

## Activities

1. Go to the
   **Basic Data** screen
   **.**
2. Check whether the original file is stored on a server or a frontend computer.

   You can only perform the
   **CheckIn archive**function for files that are stored on a server or a frontend computer.
3. Choose
   **Extras** → **Originals** → **File 1 (2)** → **Check in archive**.

   If you have a choice of archive available for the workstation application, a dialog box appears. Choose an archive.

   The system determines the path for the archive. You see the message: Archiving completed successfully.

   The workstation application for
   **File 1 (2)** is protected against any changes. The path for the storage location is not displayed. You only see the archive.
