# Search Functions (SAP GUI)
Source: https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/1317b7d3a93c4763a041b49532666fd7/24ffea529113b167e10000000a441470.html?locale=en-US&version=2025.001

## Use

> **Note**
>
> This section is relevant only for document management (DM) on the SAP GUI. For information about finding documents on the PLM Web UI, see [Search Functions (PLM Web UI)](205-search-functions-plm-web-ui.md).

The system includes options for finding documents if you do not know the document key or only know part of the key.

## Features

**Search Criteria**

You can use known data for the document search function that is either directly related to the document info record or comes from the environment of the document. This data is known as selection criteria.

The following data will lead to a quick result in the document search:

- Data from the document info record
- Characteristic values from the class that was used to classify the document
- Key data of an object that is linked to the document
- Text elements from short or long texts
- Key data of a document from the document hierarchy
- Signature data

  > **Note**
  >
  > You can also set up the [document browser](07-document-browser-on-sap-gui.md) for your document search (see [Enhanced Document Search](204-enhanced-document-search.md)).

**Options for Finding a Document**

The search function you choose depends on the known document data. The following table shows which known document data you can use for which functions for finding documents.

| If you know the following data... | Then search using... |
| --- | --- |
| - Data from the document info record - Characteristic values from the class that was used to classify the document - Key data of an object that is linked to the document - Text elements | The [find document function](186-the-process-of-finding-documents.md) |
| Key data of a linked SAP object from the PLM area | The [product structure browser](323-product-structure-browser.md) |
| Key data of any document from the document hierarchy | The explosion of [links between documents](71-creation-of-a-simple-document-hierarchy.md) |
| Signature data | The [digital signature](78-finding-a-document-with-a-digital-signature.md) |

> **Note**
>
> You can also use the Internet to search for documents.
