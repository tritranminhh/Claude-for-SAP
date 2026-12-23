# Processing Documents from Document Lists
Source: https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/1317b7d3a93c4763a041b49532666fd7/c5e7e4535dd4414de10000000a174cb4.html?locale=en-US&version=2025.001

## Use

You can process either an individual documents or several at a time from the document list for example
**Display**
.

> **Note**
>
> **Recommendation**
> If you searched for documents using different criteria the results are displayed in several document lists. If you want to process these documents together in
> **one**
> work step you can create a
> [Worklist](201-processing-document-from-the-worklists.md)
> and process the documents from the worklist.

## Prerequisites

You must define the checks in an enterprise-specific program when you want to start enterprise-specific processes for individual processes. In the standard SAP System the function module DMS\_PROC\_DOC\_DELETE is available that you can use to set the deletion indicator for selected documents (development class CV, function group CV100).

Enter this program in Customizing
**Document Management**
; under
**General Data** → **Enter processing procedure for documents.**

## Procedure

1. Select the document that you want to process with the same function.
2. Choose on of the possible processing functions:
3. |  |  |
   | --- | --- |
   | **Document info record** | **Original application file** |
   | **Display**  **Change** | **Display**  **Print** |

   If you chose
   **(Display original application file)**
   and
   **several**
   original application files exist for the document info record a dialog box appears. Choose the application for displaying the original application file. Double-click to start the application with the original application file.
4. Start the enterprise-specific process as necessary.
