# Original Application File of a Document Info Record
Source: https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/1317b7d3a93c4763a041b49532666fd7/0916e7524dfeb167e10000000a441470.html?locale=en-US&version=2025.001

## Definition

Collection of related data that reports the real information about an object or product.

In the area of product data management (PDM), information that defines a product is maintained in digital files. These electronic documents make up a closed data amount that can be very different:

- File in graphic formats for 2D engineering and design drawings or assembly instructions
- Text files for load reports or specifications
- 3D models
- Pictures (scanned drawings, photos)
- Program files

> **Note**
>
> **Example**
> You create two document info records and two original application files:
> **Document 1:** You enter a design drawing that was created with a CAD program for the document info record. You compile extensive documentation in the form of a text file using a word-processing program.
> **Document 2:** You manage two different representative forms for one drawing. In the document info record you create the original application file in the original EDP format and a file in a pixel format based on the original application file.

## Structure

The state of an original application file depends on its medium. For example, you can have the following original application files:

- Original application files that are stored on paper in a filing cabinet

  You can manage these original application files with the document management functions and organize how they are processed. Processing the document info record directly is not possible.
- Digital original application files

  You can manage these original application files with the document management functions and organize how they are processed. They can also be directly processed using document management.

  You start the chosen workstation application, such as Microsoft Word, directly from document management in order to process it. You can also store special processing statuses in a secure area for later retrieval. You can set the scope of each original application file for each workstation application. You can maintain more than one content version for an original application file (see
  [Creating Content Versions](111-creating-content-versions.md)). Each content version can have one or more additional files assigned to it.

## Integration

The document info record contains the
metadata for an original application file. They are necessary for managing and controlling processing flow of original application files.

To process digital original application files, such as text files, you must set the workstation application, for example, Microsoft Word and enter the storage data.

The following overview summarizes the data from the document info record that controls processing of original application files.

| Data | Description |
| --- | --- |
| [Document type](32-document-type.md) | - Sets the storage options in the secure area  The following options are available for document management (DM) on the SAP GUI:    - Storage using the Knowledge Provider in defined storage systems See:     [Storage of Data in Storage Systems Using the Knowledge Provider](131-storage-of-data-in-storage-systems-using-the-knowledge-provi.md)   - Storage in secure areas of DM that are defined in Customizing for document management (SAP Database, archive, vault)  See:     [Storage in Secure Areas of Document Management](134-storage-in-secure-areas-of-document-management.md) For DM on the PLM Web UI, only the Knowledge Provider can be used to store original application files (see   [Storage of Data in Storage Systems Using the Knowledge Provider](131-storage-of-data-in-storage-systems-using-the-knowledge-provi.md)). - Sets the number of original application files that can be entered in a document info record  The following applies to DM on the SAP GUI:    - Unlimited number when the document type supports storage using Knowledge Provider.   - Maximum two original application files (     **file 1** and     **file 2**), when storage is controlled by DM. For DM on the PLM Web UI, the number is unlimited because storage is carried out using the Knowledge Provider. |
| [Workstation application](117-workstation-application-for-processing-originals.md) | Sets the program that is used to create and process the original application files.  Many settings are possible in Customizing. You can set the working directory for processing stored original application files. |
| [Document status](49-status-management.md) | The processing flow can be controlled using a status network (see [Status Management](49-status-management.md)). The status types Original in processing (O) and CheckIn Status (C) are supported for processing original application files. |
| [Authorizations](25-authorization-objects-for-documents.md) | You can define authorizations for any processing functions for original application files. |

**Processing Functions**

The selection of functions depends on where the original application file is saved. The following overview lists the most important functions for processing original application files.

| Where original application file is stored | Functions |
| --- | --- |
| Local or on a file server | - Create  [Maintaining Data for the Original Application File (SAP GUI)](127-maintaining-data-for-the-original-application-file-sap-gui.md)  [Maintaining Data for the Original Application File (PLM Web UI)](128-maintaining-data-for-the-original-application-file-plm-web-u.md) - Edit  [Processing an Original Application File](142-processing-an-original-application-file.md) - Display  [Displaying Original Application Files](139-displaying-original-application-files.md) - Print - Check in to a secure storage area  [Storing Original Application Files](57-storing-original-application-files.md) |
| Secure storage area | - Create  [Maintaining Data for the Original Application File (SAP GUI)](127-maintaining-data-for-the-original-application-file-sap-gui.md)  [Maintaining Data for the Original Application File (PLM Web UI)](128-maintaining-data-for-the-original-application-file-plm-web-u.md) - Edit  [Processing an Original Application File](142-processing-an-original-application-file.md) - Display  [Displaying Original Application Files](139-displaying-original-application-files.md) - Print |
