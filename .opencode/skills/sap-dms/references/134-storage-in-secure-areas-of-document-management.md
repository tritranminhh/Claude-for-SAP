# Storage in Secure Areas of Document Management
Source: https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/1317b7d3a93c4763a041b49532666fd7/4e9ff35287406304e10000000a423f68.html?locale=en-US&version=2025.001

## Use

> **Note**
>
> This section of the documentation is relevant only for document management (DM) on the SAP GUI. It is not relevant for DM on the PLM Web UI.

We use the term **secure storage area** to define a storage location that, for
security reasons, cannot be accessed using the file manager of the frontend computer. The
storage data is displayed in the document info record only in the
storage category. The path in the file system as well as the file name are no longer
necessary. Original application files that are stored in a secure storage area can therefore
only be processed using the Document Management.

## Integration

You can only access original application files that are stored in secure storage areas by processing the document info record. The secure storage areas are defined in Customizing
**Document distribution** and are part of the authorization checks of DMS.

> **Note**
>
> You can also use secure storage areas that are managed by the
> [SAP HTTP Content Server 4.5 Interface](https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/1317b7d3a93c4763a041b49532666fd7/4d0551f0eaa85c4be10000000a42189e.html?locale=en-US&version=2025.001).

**See:**
[Storage Data in Storage Systems (using the Knowledge Provider)](131-storage-of-data-in-storage-systems-using-the-knowledge-provi.md)

## Prerequisites

In Customizing for
**Document Management**, under
**General data** → **Define data carriers**, you must define the data carrier types for the data carriers that are to be used as secure storage areas.

## Features

The following data carrier types are supported as
**secure storage areas** for storing original application files:

- [SAP Database](135-checking-an-original-application-file-into-the-sap-database.md) (settings available in standard SAP System)
- [Archive](136-checking-an-original-application-file-into-an-archive.md) (selection in Customizing
  **Document Management** and data transport using the SAP ArchiveLink interface)
- [Vault](137-checking-an-original-application-file-into-a-vault.md) (definition in Customizing
  **Document Management**)

**Checking an Original Application File into a Secure Storage Area**

In its processing phase, an original application file is usually to be found on a file server (for example, server hs0011). This file server can be accessed by means of the file manager.

If you have to store certain processing statuses of an original application file (for example,
ju52.tif) in a secure storage area, the system creates a copy of the original application
file. The storage data of the file in its processing phase (for example, server hs0011) is
ignored for further processing in the Document Management. Once you have checked the
original application file into the secure storage area, you can no longer change the
workstation application in the **File12** field.

The following graphic shows the check-in procedure from a file server to a secure storage area.

![diagram](images/134-storage-in-secure-areas-of-document-management-img1.png)

**Processing in a Secure Storage Area**

There are additional checks for
[Processing an Original Application File in a Secure Storage Area](143-processing-an-original-application-file-in-a-secure-storage.md).

By using the
[Resetting the Storage Data of Original Application Files (SAP GUI)](144-resetting-the-storage-data-of-originals-sap-gui.md) function you can reset the processing status of the original application file in the secure storage area to the status it had before it was placed in secure storage.
