# Resetting or Deleting Search Data
Source: https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/1317b7d3a93c4763a041b49532666fd7/6ce8e4535dd4414de10000000a174cb4.html?locale=en-US&version=2025.001

## Use

You delete or reset search data if

- No documents were found using the given search data.
- You want to find documents with other data.

## Deleting Individual Search Data

You delete individual search data on special tab pages.

1. Choose a tab page such as
   **Classification**
.
2. Delete the data.
3. Choose another tab page or start the find function with
   **Execute**
.

The deleted document data are no longer read during the find function.

## Resetting all Search Data

You delete the search data on
**all**
tab pages with
**one**
work step by using the
**Reset**
function.

There are then no longer any restricting data for the document find. The following fields are exceptions:

|  |  |
| --- | --- |
| **Fields with default values** | **Result** |
| **Language** | Logon language |
| **Maximum number of hits** | 100 |
