# Creating Variants for Report RMCADATA
Source: https://help.sap.com/docs/ABAP_PLATFORM_NEW/a602ff71a47c441bb3000504ec938fea/4f30f3ff846c18cae10000000a42189e.html?locale=en-US&version=202510.001

## Prerequisites

The report
**RMCADATA** copies the data from work items that were completed within a particular
**Analysis Period**. The analysis period is set in the selection criteria of the report by setting an
**end date** (single value or interval).

Create a variant to specify values for the selection criteria of a report that are then set when the report is started and allow the report to be executed in the background.

## Procedure

Carry out the following steps in the
**ABAP Editor**.

1. Create a variant of the report
   **RMCADATA**.

   The variant maintenance screen appears.
2. Enter a date of your choice in the field
   **Finish Date**.
3. Choose
   **Continue** to exit variant maintenance.

   A screen appears with the attributes of the variant.
4. Enter a short text in the field
   **Description**.
5. Select the column
   **Selection Variable** for the field
   **Finish Date**.
6. Then choose
   **Selection Variables**.

   A screen appears where you can select the variant variables.
7. Select the traffic light under the letter
   **D** (
   **Dynamic date calculation**) so that it turns green.
8. Enter a dynamic analysis period in the field
   **Variable Name**.

   Depending on how often you schedule the report, in other words how often you want to copy the runtime data into the information system, enter one of the following values for the name of the variable: (Use F4 help to make an entry).

   - Current Date
   - Current date +/- ??? days. Replace ??? with a negative value of your choice.
9. Save the variant variables.
10. Save the attributes of the variant.

## Result

You have created a variant of the report program
**RMCADATA** that uses dynamic date calculation to specify an analysis period.
