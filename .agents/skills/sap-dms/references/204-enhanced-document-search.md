# Enhanced Document Search
Source: https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/1317b7d3a93c4763a041b49532666fd7/2ee6e4535dd4414de10000000a174cb4.html?locale=en-US&version=2025.001

## Use

In the document search, there are two possible ways to display your search results:

- In a [document list](194-evaluation-and-processing-of-the-document-list.md)
- As [thumbnails](108-thumbnails-sap-gui.md)

The integration of the **SAP Easy Document Management** folder structure allows the search to focus on particular folders and thus restrict the number of hits.

## Integration

You can use the **SAP Easy Document Management** folder structure to edit documents in **Document Management (CA-DMS)**, as required (see [Document Browser](07-document-browser-on-sap-gui.md) ).

## Prerequisites

You have activated the **SAP ECC Extension (PLM extension)**.

## Features

- You can branch to the folder structure in **SAP Easy Document Management** by choosing the **Document Browser** pushbutton.
- You can use the pushbutton to start the search for a document info record either focused on a single folder or on all personal and public folders. The system displays a selection screen on which you can enter your search criteria.
- You can use the secondary mouse button to reset the selection of folders and documents you made for the search.
- The **Display Document As...** pushbutton allows you to specify whether the search result is output as a **table** (document list) or with a **thumbnail** (for the document info records whose originals have an image assigned to them). You can switch from one display to the other.
- In the **search result with thumbnails**, you can, for example, carry out the following actions from the standard ALV tree control:

  - The **Change Layout...** ( ) pushbutton allows you to specify how many thumbnails you want to display per screen.
  - You use the **Table** pushbutton to go back to the document list.
  - Display originals ( )
  - Print originals ( )
  - Display document info record ( )
  - Change document info record ( )
  - Navigate to the product structure for the document info record ( )
- In the **table** (document list) you can, for example, carry out the following additional actions from the standard ALV tree control:

  - You use the **Thumbnails (Images)** pushbutton to go back to the document display with thumbnails.
  - Print list ( )
  - Set filter ( )
  - Choose layout ( )
  - Send ( )

## Activities

To find a document, proceed as follows:

1. Choose one of the following options for selecting your documents: **Selection Screen, Browser**, or **Selection Screen and Browser**.
2. Choose ( **Find** ).
3. Enter your search criteria.
4. Choose either **Thumbnails (Images)** or **Table** to display your search results.
