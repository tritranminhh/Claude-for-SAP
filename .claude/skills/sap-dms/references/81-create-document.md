# Create Document
Source: https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/1317b7d3a93c4763a041b49532666fd7/428ee752dc60287ee10000000a44176d.html?locale=en-US&version=2025.001

## Use

You can create a document in different processing situations using different functions. Here, you create a document info record that stores all of the data required to process and manage a document (original application file).

> **Note**
>
> The processing functions for documents are also available in the browser in the context menu of a document (see [Document Browser on SAP GUI](07-document-browser-on-sap-gui.md) or [Document Browser on the Web UI](19-document-browser-on-the-web-ui.md)).

## Prerequisites

You have carried out the necessary steps in the **Control Data** section in Customizing for **Document Management**.

> **Caution**
>
> After you have saved a document, you cannot assign a different document type to the document. You can still change the Customizing settings for the document type, for example, you can change fields such as the **Description** field from mandatory to optional. However, we do not recommend changing fields from optional to mandatory.

## Features

The following overviews show which functions you can call in the different processing situations.

Functions in Document Management on SAP GUI

| **Activity** | **Where** | **Function** | More Information |
| --- | --- | --- | --- |
| Create a new document | **Document Management** menu | **Document** → **Create** | [Creating a Document (SAP GUI)](83-creating-a-document-sap-gui.md) |
| Create document by copying **template document** (same document type) | **Document Management** menu | **Document** → **Create (using templates or by copying)** | [Copying a Document (SAP GUI)](85-copying-a-document-sap-gui.md) |
| Create new version by copying **template document** (highest existing version) | Initial screen  **Document** → **Edit** | **Document** → **New version (from initial screen)** | [Creating a New Version from the Initial Screen (SAP GUI)](89-creating-new-versions-from-the-initial-screen-sap-gui.md) |
| Create new version by copying **template document** (version that is being processed in the current session) | Processing the document, for example, on the **Document Data** tab page | **Document** → **New version (from Basic Data screen)** | [Creating New Versions During Document Processing (SAP GUI)](91-creating-new-versions-during-document-processing-sap-gui.md) |

Functions in Document Management on PLM Web UI

| Activity | Where | Function | More Information |
| --- | --- | --- | --- |
| Create a new document | **Documents** work center on the PLM Web UI | **Documents** → **Create Document** | [Creating a Document (PLM Web UI)](84-creating-a-document-plm-web-ui.md) |
| Create a document by copying a **template document** (same document type) | [Copying a Document (PLM Web UI)](87-copying-a-document-plm-web-ui.md) |
| Create a new version by copying a **template document** | [Creating New Versions from the Initial Screen (PLM Web UI)](90-creating-new-versions-from-the-initial-screen-plm-web-ui.md) |
