# Preparing the Integration of the Workflow Capability
Source: https://help.sap.com/docs/ABAP_PLATFORM_NEW/a602ff71a47c441bb3000504ec938fea/e6ddbe4050b1401990e33d1b180f2665.html?locale=en-US&version=202510.001

To integrate workflow capability within the SAP Workflow Management into `SAP Business Workflow`, there is the generic standard task TS77408500.

## Context

You create a new task that behaves like a background task but stays in status STARTED until the workflow capability sends a completion event to
the ABAP stack.

## Procedure

1. Copy the standard task TS77408500.
   1. Start transaction PFTS.
   2. Enter the standard task identifier 77408500.
   3. Choose **Copy** and follow the instructions. Use your own object abbreviation and development
      package.
2. Edit the task and add the needed container element. See [Adjust the Task Container](684-adjust-the-task-container.md).
3. Save the task.
4. Integrate this task into your Business Workflow and do the mapping into this new task.
5. Activate the workflow.
