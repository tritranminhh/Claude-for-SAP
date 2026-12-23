# Tab Page Basic Data
Source: https://help.sap.com/docs/ABAP_PLATFORM_NEW/a602ff71a47c441bb3000504ec938fea/4f2a028f907918c4e10000000a421937.html?locale=en-US&version=202510.001

## Use

This tab page of the
[work item display](64-work-item-display-standard-view.md) displays the attributes, description and attachments for the work item. Apart from the
**Priority**, you cannot make any changes here.

## Features

**Deadlines**

These are the deadlines that are monitored by the workflow system. Deadlines without entries are not monitored.

- **Start by** (latest start)
- **End by** (latest end)

Depending on whether the work item represents a step in the workflow or a task, the deadlines were either specified when this step was defined in the workflow definition or when the task was started in dialog.

To display all of the deadlines for the work item, choose
**Workitem** → **Deadlines**.

**For more information, see**

- **Forwarded by**

  If the work item was forwarded to you, the name of the forwarding party is entered here.
- **Priority**

  The priority of a work item results from the definition of this step in the workflow definition. The priority acts as a sort criterion for organizing the work items in the Business Workplace.

  You can change the priority here.
- **Status text**

  The current processing status is expressed by the
  [Work Item Status](38-status-of-a-dialog-work-item.md).
- Generation date and processing date
  **(processed from)**

  These are the actual dates and times (when the work item was created and when processing was started).

Using the
**Messages** function, you can display the return codes for processed work items, which were returned to the workflow system after execution of the object method.

**Work item description**

A description of the work item to be executed is provided at the bottom left of this tab page.

The task description is written in the task definition. It is used for information purposes and generally contains instructions and recommendations on processing the work item displayed.

**Attachments**

The titles of all the attachments added to this work item or, if the work item is part of a workflow, to the preceding work items are shown in the lower right of this tab page.
