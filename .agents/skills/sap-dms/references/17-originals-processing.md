# Originals Processing
Source: https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/1317b7d3a93c4763a041b49532666fd7/183cdd52fd04bf66e10000000a441470.html?locale=en-US&version=2025.001

## Use

On the PLM Web UI, you can process original application files on the
**General Data** tab page in the
**Originals** screen area and on the
**Originals Processing** tab page. You can assign one or more originals to a document. In the process of creating a document, the original may need to be modified many times.

## Features

**Creating Originals**

There are different ways of creating originals. Depending on your business process, you can create an original based on a template or assign an existing original.

You can also create a new version. A new version can be generated, for example, if the content of the document is subject to a major change and the previous version has a locked status such as
**Released**.

**Storing Originals**

On the PLM Web UI, only the Knowledge Provider can be used to store originals in a secure area. For more information, see
[Storage of Data in Storage Systems Using the Knowledge Provider](131-storage-of-data-in-storage-systems-using-the-knowledge-provi.md).

## Activities

You can perform the following functions for originals:

| Function | Description | More Information |
| --- | --- | --- |
| **Add Original** | You can assign an existing original to a document info record by choosing the **Add Original** pushbutton.  In this case, you must specify the workstation application only if you have defined multiple workstation applications. | [Adding Originals](129-adding-originals.md) |
| **Create** → **New Original with Dialog**  **Create** → **Create File from Template** | You can assign an existing original to a document info record ( **New Original with Dialog**), or create a new original from a template and assign it to the document info record ( **Create File from Template**).  In this case, the system displays a dialog box in which you must specify the workstation application, as well as additional information such as the description. | [Creating Originals](130-creating-originals.md) |
| **Check In** → **Check In** | After you have added an original to a document, you must check in the original so that it is stored in a secure storage area. | [Storage of Data in Storage Systems Using the Knowledge Provider](131-storage-of-data-in-storage-systems-using-the-knowledge-provi.md)  [Checking In Originals (PLM Web UI)](132-checking-in-originals-plm-web-ui.md)  [Using the Check-In As Function (PLM Web UI)](133-using-the-check-in-as-function-plm-web-ui.md) |
| **Check In** → **Check In As** | While processing an original, you may need to change the storage category of the original, for example, because the document is processed in multiple locations and there are therefore several content server installations. |
| **Check In** → **Check In As New Version** | You can create a content version of an original application file by checking in the original as a new version.  Content versions enable you to keep track of the changes to the original. If required, you can activate a previous content version and deactivate the current content version, for example, if the current version contains mistakes and is no longer valid.  You can also have the system create content versions automatically. | [Creating Content Versions](111-creating-content-versions.md)  [Creating Content Versions Manually](113-creating-content-versions-manually.md)  [Activating Content Versions (PLM Web UI)](114-activating-content-versions-plm-web-ui.md) |
| **Display** | You can display originals on your front-end computer, provided you have the required authorizations. | [Displaying Original Application Files](139-displaying-original-application-files.md) |
| **Close** | This function is valid only if the original is opened inplace (that is, opened within the browser). | For more information, see SAP Notes [1852493](https://me.sap.com/notes/1852493)  and [1871791](https://me.sap.com/notes/1871791). |
| **Edit** | After you have assigned an original to a document info record, you may need to edit the original several times.  When you edit the original, the system transfers a copy of the original from the secure storage area to the working directory of your computer. The original is checked out and changes are saved locally only. When you are finished, you can check the original back into the secure storage area. | [Processing an Original Application File](142-processing-an-original-application-file.md) |
| **Reset Check-Out** | You can reset the check-out of an original application file. This enables you to undo changes that you have made to the original after you checked it out of the secure storage area. | [Resetting the Storage Data of Originals (PLM Web UI)](145-resetting-the-storage-data-of-originals-plm-web-ui.md) |
| **Additional Files** | You can add additional files to an original (for example, a 2D version of a 3D original application file). | [Adding Files to an Original (PLM Web UI)](116-adding-files-to-an-original-plm-web-ui.md) |
| **Remove** | You may need to remove an original from a document. | To remove an original, select it in the **Originals** table and choose the **Remove** pushbutton. To complete the procedure, you must save the document. |
| **Copy To** | You may need to copy an original to a local directory, for example, because you want to send the original to a customer. | To copy an original, select it in the **Originals** table and choose the **Copy To** pushbutton. Follow the browser instructions to save the document locally. |

Note that you can also use the context menu to call functions for an original that you have selected in the table (for example,
**Display Original**,
**Edit**,
**Copy To**, and
**Remove**).

## More Information

[Original Application File of a Document Info Record](110-original-application-file-of-a-document-info-record.md)
