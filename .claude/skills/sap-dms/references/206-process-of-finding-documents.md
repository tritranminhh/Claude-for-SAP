# Process of Finding Documents
Source: https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/1317b7d3a93c4763a041b49532666fd7/ddaa0653f508d560e10000000a44176d.html?locale=en-US&version=2025.001

## Use

You can use the search function if you know document data or data from the environment of the document. The search results provide a list of documents that meet your selection criteria. The search results also check user authorizations, which can be derived from the classic authorization concept, PLM access control management, or both of these.

You can set up the document list so that it displays only the information that you require. From the document list, you can then process the relevant documents.

## Process

1. You enter the required selection criteria.

   In the **Documents** work center on the PLM Web UI, choose **Advanced Search**. You can enter selection criteria on the following tab pages:

   | Tab Page | Activity |
   | --- | --- |
   | **Document** | [Finding Documents Using Document Data](207-finding-documents-using-document-data.md) |
   | **Classification** | [Finding Documents Using Classification](208-finding-documents-using-classification.md) |
   | **Full Text Search** | [Finding Documents Using Full Text Search](210-finding-documents-using-full-text-search.md) |

   You can also use search queries (see [Defining Search Queries](212-defining-search-queries.md)).

   > **Note**
   >
   > **Recommendation**
   > Each document search puts a load on the TREX server for those documents that are indexed. For example, if you do not know either the document number or the document type, and you enter the special character **\*** (or blank) in both fields, the system searches through all documents on the server.
   > However, you can considerably reduce the load on the system by defining your selection criteria carefully. For this reason, the system allows you to search for documents in different ways. Enter as much data as you know to obtain as short a hit list as possible.
2. The system searches for the documents.
3. You process the search results.

   The system displays the documents that meet your selection criteria. From here, you can process the document info records and also the related original application files. For more information, see [Evaluation and Processing of the Search Results](213-evaluation-and-processing-of-the-search-results.md).
4. If required, you reset or delete the search data and perform a new search.

   You can delete the data in individual fields, or you can delete the search data on all tab pages by choosing the **Clear**pushbutton.
