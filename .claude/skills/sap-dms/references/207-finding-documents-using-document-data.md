# Finding Documents Using Document Data
Source: https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/1317b7d3a93c4763a041b49532666fd7/a0ab0653f508d560e10000000a44176d.html?locale=en-US&version=2025.001

## Context

The key fields have a decisive influence on the number of database accesses and therefore on the runtime of the search function. If you enter main parameters, the system uses only secondary indices as a starting point for further selection. You can speed up the document search by making at least one entry in the key fields. To avoid overloading the system, the maximum number of hits is set to 20 in the standard system.

## Procedure

1. In the
   **Documents** work center on the PLM Web UI, choose
   **Advanced Search**.

   The
   **Advanced Search** screen appears.
2. On the
   **Document** tab page, you can make entries in key fields and enter document data.

   Note the following:

   - You can make a generic entry in the
     **Document** and
     **Document Type** fields, for example, as follows:

     | Entry | Hits |
     | --- | --- |
     | Document: **CA\*** | **CA**P-01-02  **CA**R-10-11 |
     | Document type: **D\*** | **D**RW  **D**-1 |
   - You can also perform a generic search for the user by entering the characters you know, followed by the special character
     **\***. When you display the input help, the system displays a dialog box that contains the user name with this set of characters. For example, as follows:

     | Entry | Hits |
     | --- | --- |
     | BA\* | **BA**CH |
     | **BA**KER |
   - If you have implemented SAP Note
     [1878923](https://me.sap.com/notes/1878923), you can make multiple selections for document fields (for example, document type) by selecting
     **Advanced Options**. In the advanced option screen you can enter multiple entries or copy and paste values from a spreadsheet. Confirm your entries by choosing
     **OK**. If multiple values are entered, the
     **Advanced Search** icon is highlighted.
   - You can display the possible entries for all documents with a certain application and storage category. You
     **cannot** make a generic entry. If you enter an application in the
     **Application** field, the system searches only for document info records that have at least one original assigned to them with this application
   - The system also includes the following options for selecting documents by CAD indicator (
     **Created in CAD** checkbox):

     | Checkbox | Hits |
     | --- | --- |
     | Selected | Documents with a CAD indicator |
     | Not selected | Documents without a CAD indicator |
   - You can restrict your search by choosing a
     **status**. Choose the language-dependent abbreviation of the status in the
     **Document Status** field. The system checks the status in the logon language.
   - You can set the time frame for searching for documents using the fields
     **Date From** and
     **Date To**.
3. Confirm your entries.
4. Select another tab page or start the search function by choosing
   **Go**.

## Results

The system displays a list of documents that meet your search criteria. From this list, you can change and display documents as well as display the original application files.

## Next Steps

[Evaluation and Processing of the Search Results](213-evaluation-and-processing-of-the-search-results.md)
