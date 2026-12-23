# Document Structures
Source: https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/1317b7d3a93c4763a041b49532666fd7/e400ea529113b167e10000000a441470.html?locale=en-US&version=2025.001

## Definition

A document structure is a complete and formally structured list of linked documents including their document number, document type, document part, version, and quantity.

**Usage**

Document structures help you organize complex information (documents) by creating information units. For example, you can use a document structure to manage the entire documentation on a very complex product, which consists of a text file, several technical drawings, photographs, various service manuals, and films containing operating instructions.

## Structure

A document structure is created for a document info record.

- The document structure only contains **document items** and **text items**.
- You only enter certain quantity data as **general item data**. Only the **Item relevant to engineering** and **Item relevant to plant maintenance** item statuses are supported.
- Recursive document structures are not supported.

The following graphic shows a document structure.

![diagram](images/215-document-structures-img1.png)

Each document in a document structure can have a document structure (assembly) of its own.

> **Note**
>
> The term **assembly** comes originally from the context of material BOMs**.** In the context of document structures, this term is used to describe a set of linked documents and text items.

## Integration

You can recognize a document that has a document structure by the following:

- For DM on the SAP GUI, the **Document structure exists** checkbox is selected on the **Basic data** screen.
- For DM on the PLM Web UI, the **Document Structure** checkbox is selected on the **General Data** tab page.

You can define revision levels for a document structure to reflect the different change statuses of a product. Similar documents that contain only certain different items can be grouped together to form **variant** document structures and assigned to a joint BOM group.

You can use a document structure as an assembly more than once in different BOM categories (for example, material BOMs, equipment BOMs). See: [Multiple Use of Documents](216-multiple-use-of-documents.md). You can create a where-used list to determine the BOMs and document structures in which the assembly is used.

Note that on the PLM Web UI, you create the where-used list in the document browser (see [Document Browser on the Web UI](19-document-browser-on-the-web-ui.md)).

If you use DM on the SAP GUI, the mass change function allows you to replace an old document with a new one in several document structures or BOMs at once. This function is not available for DM on the PLM Web UI.
