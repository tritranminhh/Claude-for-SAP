# Preparing a Data Carrier
Source: https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/1317b7d3a93c4763a041b49532666fd7/6971e9521200b167e10000000a441470.html?locale=en-US&version=2025.001

## Use

> **Note**
>
> This topic is relevant only for document management (DM) on the SAP GUI. It is not relevant for DM on the PLM Web UI.

Original application files are stored on different data carriers.

The following computers are define as
**Data carriers**in the area of DMS:

- Computer that is used to process the original application files (Server and frontend computer)

  In most cases, you can access these computers (data carriers) over the network.
- Computer where the workstation applications is installed for processing original application files (Server and frontend computer)

  In most cases, you can access these computers (data carriers) over the network.
- Computer where the secure area is set up and storage is controlled by DMS:
- [SAP Database](135-checking-an-original-application-file-into-the-sap-database.md)

  These secure areas are already set up in the standard SAP System.
- [Archive](136-checking-an-original-application-file-into-an-archive.md)

  The data transfer is done using the SAP ArchiveLink interface.
- [Vault](137-checking-an-original-application-file-into-a-vault.md)

  Vaults are defined in Customizing
  **Document Management**.

  > **Note**
  >
  > **Example**
  > In the following example, three data carriers are necessary for processing the original application files:
  > Microsoft Word is installed on the
  > **frontend computer** as a workstation application. You are processing a text file that is saved on a
  > **server**. After processing save the file in the
  > **secure area** for later proof.

  > **Note**
  >
  > Additionally to these data carriers you can use storage systems that are controlled by the Knowledge Provider as secure storage systems. The storage systems are defined in Customizing of Document Management and not as data carrier types. The definition of storage systems is done in special activities.
  > See also:
  > [Storage of Data in Storage Systems Using the Knowledge Provider](131-storage-of-data-in-storage-systems-using-the-knowledge-provi.md)

## Prerequisites

The settings for the data carrier are defined in Customizing
**Document management** → **General data**.

The following settings are necessary:

| Data that is necessary | Activity in Customizing |
| --- | --- |
| You must define a **data carrier** for your frontend computer.  Example:  PC (PC with operating system Windows NT) | **General data** → **Define data carrier type "Server, frontend computer"** |
| You must define a **data carrier** for the archive and vault. | **General data** → **Define data carrier** → **Define data carrier type archive** and **Define data carrier type vault** |
| So you can transfer data among all the computers of your network you must control the processing access for the desired computer combination (frontend computer / data carrier of original application file). | **General data** → **Define data carrier** → **Set up mount points / logical drives** |

In
**Document Management**, every data carrier is identified by a logical name. You define the data carrier for the individual frontend computers PC003634 and PC00345678 as well as the server DEMO1 and PPSERV.

## Features

You can store original application files on the following data carriers:

- Server that can be accessed using the file manager.

  The storage location that you enter in the document info record consists of the data carrier and the path in the file system.
- [Secure storage area](134-storage-in-secure-areas-of-document-management.md)

Once an original application file has reached the stage where it needs to be recorded, either for security or legal reasons, you can save it in a secure storage area. The path for these data carriers is not shown in the document info record.

The following graphic shows the transport paths for an original application file to the different storage locations. This example explains how the transport occurs in secure areas when it is controlled by DMS (archive, vault, SAP Database).

![diagram](images/126-preparing-a-data-carrier-img1.png)

.
