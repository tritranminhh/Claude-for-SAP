# The Process of Finding Documents
Source: https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/1317b7d3a93c4763a041b49532666fd7/b0e7e4535dd4414de10000000a174cb4.html?locale=en-US&version=2025.001

## Purpose

The search function **Find documents** can be executed when you know document data or data from the environment of the document.

The results of the find documents function are listed with all documents that fulfill the selection criteria.

- You can set up the document list so only the desired information is displayed.
- You can further process the documents from this document list.

## Process

Entering the Selection Criteria

Start the search with **Document** → **Find**. You see the **Find Document: Selection criteria**. Four tab pages support entering selection criteria:

|  |  |
| --- | --- |
| **Tab pages** | **Activity** |
| **Document data** | [Finding a Document using Document Data](187-finding-documents-using-document-data.md) |
| **Classification** | [Finding a Document via Classes](188-finding-documents-using-classification.md) |
| **Linking objects to a document** | [Finding a Document via Object Links](189-finding-documents-using-linked-objects.md) |
| **Texts** | [Finding a Document via Text Elements](190-finding-a-document-via-text-elements.md) |

> **Note**
>
> **Recommendation**
> Each search for documents puts a load on the system by accessing the database. For example, if you do not know either the document number or the document type, and enter the special character **\*** (or blank) in both fields, the system searches through all the documents in the system.
> However, you can considerably reduce the load on the system by defining your selection criteria carefully. For this reason, the system allows you to search for documents in different ways. Enter as much data as you know to obtain as short a hit list as possible.

**The Process of Finding Documents**

The following graphic shows the internal process of searching for a document.

![diagram](images/186-the-process-of-finding-documents-img1.png)

**Processing the Document List**

The results of the find documents function are listed with all documents that fulfill the selection criteria. You can process the list the documents as well as the allocated original application files.

**See also:**[Evaluation and Processing of the Document List](194-evaluation-and-processing-of-the-document-list.md)
