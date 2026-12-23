# Reporting and Analysis
Source: https://help.sap.com/docs/ABAP_PLATFORM_NEW/a602ff71a47c441bb3000504ec938fea/4f349b732acb2786e10000000a42189d.html?locale=en-US&version=202510.001

## Procedure

In this first test, you will take a look at the work item analysis function.

1. Choose **Tools** → **Business Workflow** → **Development** → **Reporting** → **Work Item Analysis** → **Work Items Per Task**.

   The **Work Items Per Task** screen is then displayed.
2. Select the monitoring period **Today**.
3. Select the work item type **(Sub)Workflow** only.
4. Choose.

   The system then determines all of the workflows that were started today. These are then listed on the **Work Items Per Task from <Date> to <Date>** screen. The number of work items in each workflow is also shown here.

   > **Caution**
   >
   > Make sure that you only ever analyze the work items for your workflow and your notification of absence.
5. Display the list of associated work items by double-clicking the workflow ID.

   Both the workflows you just started for this workflow identification are displayed with status **Completed**.
6. Select a work item ID and choose.

   The **Workflow Log** screen is then displayed.

   For information on the workflow log, see [Workflow Log: Standard View](68-workflow-log-standard-view.md) in the documentation for **SAP Business Workflow**.
7. Exit the work item analysis function.
