# Full Text Search for Original Application Files
Source: https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/1317b7d3a93c4763a041b49532666fd7/8235bf53d25ab64ce10000000a174cb4.html?locale=en-US&version=2025.001

## Use

You can use the full text search to find document according to known data in the original application file.

## Integration

The full text search is done using [Content Management Service](https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/1317b7d3a93c4763a041b49532666fd7/4cfcc40799715c4be10000000a42189e.html?locale=en-US&version=2025.001) (component of the [SAP Knowledge Provider](https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/1317b7d3a93c4763a041b49532666fd7/4cfcc1f48d5d43f1e10000000a42189e.html?locale=en-US&version=2025.001) ). **See:**[Document Search in the World Wide Web](202-find-documents-in-the-world-wide-web.md)

## Prerequisites

Storage Data of Original Application Files

The full text search only reads original application files that are stored in the Knowledge Provider.

**Settings in the SAP System**

1. The Content Server is installed
2. Set the Content Server for indexing preparation:

- Start the function **Monitoring** for Knowledge Provider (transaction code SKPR07).

- Enter the document class DMS\_PCD1.
- Select **Edit** → **Administration**.

A dialog box appears where the following data is preset:

|  |  |
| --- | --- |
| Document Area | DMS |
| Administration table | DMS1DIDSTA |
| Class can be indexed | X |

- Set the indicator **:****Setup indexing.**

1. Select in Customizing of **Document Management** the MIME types that you want to be read for the full text search; under **General Data** → **Settings for storage systems** → **Create** → **MIME types for full text search**.

1. Schedule the full text search for cyclical background preparation.

Execute transaction **Start job** (transaction code SM36).

Schedule the job for the following ABAP program: RSTIRIDX (Report for indexing stored documents).

## Features

The IMS full text search allows you to use a known character string form the content of the original application file in a search.

You can start a full text search in the following processing situations:

- Standard SAP System: Function **Document** → **Find**
- Internet scenario [Finding Documents in the World Wide Web](202-find-documents-in-the-world-wide-web.md), for example from the Workplace

## Activities

On the initial screen of the document search enter known data from the document info record such as **Person responsible**.

In the lower section of the screen you can enter the search text with the known character string form the original application file.

The result is a list of documents that you can process.

**See:**

[Evaluation and Processing of the Document List](194-evaluation-and-processing-of-the-document-list.md) (for processing in the SAP System)

[Document Search in the World Wide Web](202-find-documents-in-the-world-wide-web.md)
