# Creating a New Version
Source: https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/1317b7d3a93c4763a041b49532666fd7/bbbec8521804a91ae10000000a44538d.html?locale=en-US&version=2025.001

## Use

You create a new document version if the following conditions apply:

- Some of the data of the existing, original document version must be changed.
- The processing status of the existing, original document version has to be saved and processed further.

## Integration

You define version assignment in Customizing for
**Document Management** under
**Define Document Types**.

**See:**
[Document Version](36-document-version.md)

## Prerequisites

At least one document version exists.

## Features

When you create a new version, the system checks the data from the source document:

The following overview shows you the data you can copy.

| The following exists for the source file... | Activity |
| --- | --- |
| **Object links** | - If you want to copy objects (for example, materials), select them and choose   **Continue.** - If you do not want to copy the objects proceed as follows:    - On the SAP GUI, choose     **Cancel**.   - On the PLM Web UI, do not select the objects. Choose     **Continue**. |
| **Original application files** that **are not stored** in a secure area (storage category), that is, the originals are checked out | - If you want to copy original application files, proceed as follows:    - On the SAP GUI, select the files and give them a new file name. Choose     **Continue**.   - On the PLM Web UI, select the files and choose     **OK**. - If you do not want to copy the original application files, choose   **Cancel**. |
| **Original application files** that **are stored** in a secure area (storage category) | Original application files that are stored in a secure area are copied **without query**. |
| **Reservations** in Engineering Change Management | - If you want to copy a change number choose   **Copy**. - If you do not want to copy the change number choose   **Cancel.** |

When you create a new version, the following data can be copied:

- Data of an existing version with the highest version number
- Data of the version that is currently being processed

## More Information

[Creating New Versions from the Initial Screen (SAP GUI)](89-creating-new-versions-from-the-initial-screen-sap-gui.md)

[Creating New Versions During Document Processing (SAP GUI)](91-creating-new-versions-during-document-processing-sap-gui.md)

[Creating New Versions from the Initial Screen (PLM Web UI)](90-creating-new-versions-from-the-initial-screen-plm-web-ui.md)
