# Search Functions (PLM Web UI)
Source: https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/1317b7d3a93c4763a041b49532666fd7/c5a10653f508d560e10000000a44176d.html?locale=en-US&version=2025.001

## Use

> **Note**
>
> This section of the documentation is relevant only for document management (DM) on the PLM Web UI. For information about searching for documents on the SAP GUI, see [Search Functions (SAP GUI)](184-search-functions-sap-gui.md).

You can search for documents if you do not know the document key or you only know part of the key. The PLM Web UI DM search uses the PLM Web UI search functions, which in turn are based on `SAP NetWeaver` Embedded Search.

## Features

**Quick Search**

The quick search is available as a single input field in the **Documents** work center on the PLM Web UI. You enter a search string and the system returns a list of documents. The system performs the search on the following elements:

- Data from the document info record
- Characteristic values from the class that was used to classify the document
- Key data of an object that is linked to the document
- Text elements from short texts and original files

**Advanced Search (Selection Criteria)**

In addition to the quick search, you can start an advanced search based on specific values from the document data (for example, document type). You use known data that is either directly related to the document info record or comes from the environment of the document.

The following data leads to a quick result in the document search:

- Full text search
- Data from the document info record
- Characteristic values from the class that was used to classify the document
- Key data of an object that is linked to the document
- Text elements from short texts and original files

## More Information

[Process of Finding Documents](206-process-of-finding-documents.md)

[Evaluation and Processing of the Search Results](213-evaluation-and-processing-of-the-search-results.md)
