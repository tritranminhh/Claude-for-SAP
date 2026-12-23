# Finding Documents Using Classification
Source: https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/1317b7d3a93c4763a041b49532666fd7/6a1b16539a149a06e10000000a44176d.html?locale=en-US&version=2025.001

## Context

This function allows you to use all search options that are available in the classification system. The system searches for all documents that match your search criteria (such as characteristic values). You see a list of documents that match your criteria. From this list, you can select documents by entering other selection criteria (for example, a text string). You can use this function only for documents that have been classified.

## Procedure

1. Open the advanced search for documents and choose the **Classification** tab page.
2. Enter the class and class type.

   In the standard system, class type 017 (document management) is set for documents.

   > **Note**
   >
   > The class data remains even when you repeat a search. You can recognize class data by its tab page. The title Classification is indicated by the character (\*).
3. Choose the **Get All Characteristics for Selected Class** pushbutton.

   The system lists all characteristics of the class entered, for example, format and paper quality.
4. Restrict the search area by assigning values to the characteristics, such as, format and legal size.

   The system only selects objects whose characteristics have values that match your entries.
5. Confirm your entries.
6. Choose another tab page or start the search by choosing **Go**.

## Results

If the system finds documents based on the entered values, you can change and display documents and display original application data from the list.

See also: [Evaluation and Processing of the Search Results](213-evaluation-and-processing-of-the-search-results.md)
