# Document Search
Source: https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/1317b7d3a93c4763a041b49532666fd7/2dcbd92a620749698e72c831c07ab0d6.html?locale=en-US&version=2025.001

The search function in the SAP Fiori launchpad enables you to search documents. You can
use the document search to search for an existing document info record (DIR). You can search
for a DIR across different business objects configured in your system.

The benefits of document search include:

- Easy access of search field from every page
- Support for wild character
- Ability to filter search results

## Document Search Limitations

A few things to consider before you search for any DIR:

- Object link search for documents is not supported on the following objects
  - Documents associated to a material BOM
  - Documents associated to a product structure node
  - Documents associated to a product structure variant
- Extensibility of the search model is not supported
- Long text search for the **Document Info Record Description** field is
  not supported

## How to Search Document Info Record

**Prerequisite**

You have the role of `SAP\_BR\_DESIGN\_ENGINEER`.

**Procedure**

1. Go to the SAP Fiori launchpad and click **Search** icon.
2. Select Document Info Records from the dropdown list
   next to the search input field. By default, the option
   All is selected in the dropdown list.
3. To start a search, enter the term you're looking for and press
   Enter or click the magnifying glass icon next to
   the search input field.

   All the search results matching the criteria are displayed. You can view more
   results using the **Show More** button.

## How to filter the Search Results

On display of search results, you can narrow down the search results by filtering them on
following:

- CAD Indicator
- Changed By
- Created By
- Deletion Flag
- Document Type
- Document Version

## How to Navigate to Applications from Search Results

From the search results, you can navigate to different applications. For example, when
you search for business object DIR, you can navigate to following applications:

- **Create Document**
- **Change Document**
- **Display Document**
- **Find Document**
- **Manage Document**

> **Note**
>
> You're only allowed to search on specific attributes of a document. Searching on
> attributes other than the following does not provide any results even if the
> data exists in the system:
> - Changed By
> - Created By
> - Changed On
> - Created On
> - Document Type
> - Document Version
> - Document Status
> - Document Description
> - Change Number
> - Deletion Flag
> - CAD Indicator
> - User
> - Authorization Group
> - Filename
> - Lab/Office
> - Last Changed By
> - Document Contents/Plain Text

You can perform a document content search by entering a part of the text present within
the attached document. To use this feature, you should install the SAP File Processing
for SAP HANA.

For more information, see [Setting Up SAP File Processing](https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/1317b7d3a93c4763a041b49532666fd7/a218504f2bec49ada9d77e4f00b0495c.html?locale=en-US&version=2025.001).
