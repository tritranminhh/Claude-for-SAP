# Workflow Outbox
Source: https://help.sap.com/docs/ABAP_PLATFORM_NEW/a602ff71a47c441bb3000504ec938fea/4f29ba904e23113ee10000000a42189d.html?locale=en-US&version=202510.001

## Use

The workflow outbox lists the workflows started and the work items forwarded and executed by the current user.

## Integration

Together with the
[workflow resubmissions](85-workflow-resubmissions.md) and the
[workflow inbox](85-workflow-resubmissions.md), the workflow outbox is an integral part of the Business Workplace.

A reduced version of the workflow outbox (that uses less display space) is available in the
[Workflow Builder](147-workflow-builder.md) and in the
[Workflow Test Environment](147-workflow-builder.md).

## Features

**Views in the workflow outbox**

Started workflows

This view shows work items for the tasks started by you as a user in dialog or by a triggering event whose event container contains your user name as
`\_Evt\_Creator`.

Work items executed by me

The work items executed by you are displayed in this view.

Forwarded work items

The work items forwarded by you are displayed in this view.

**Workflow Functions**

The screen area in which the workflow outbox is displayed has a toolbar containing the workflow functions and functions for configuring the list. For information about these functions, see the documentation on the
SAP List Viewer.

The following workflow functions are available in the different views of the workflow outbox and in the respective context menus:

- **Update**

  You use this function to update the workflow outbox.
- **Display work item**

  You use this function to take you directly to the
  [work item display](64-work-item-display-standard-view.md). This function is not available in the view
  **Started workflows**.
- **Change agent**

  You can use this function to
  [carry out ad hoc agent assignment](93-executing-workflows-with-ad-hoc-agent-assignment.md), if this applies to the selected workflow and a corresponding ad hoc workflow.
- **Display workflow log**

  This function takes you to the
  [workflow log](68-workflow-log-standard-view.md).
- **Displaying Attachments**

  You can use this function to display attachments of the work item of workflow. For more information, see
  [Attachment Management](74-managing-attachments.md).
- **Environment**

  - You use this function to display objects in the workflow (only for dialog work items)
  - [Display Workflow Relationships](81-workflow-relationships.md)
  - [Start Workflow](469-starting-workflows-manually.md)
  - [Create Links](79-creating-links.md)
- **Change selection period**

  - Today only
  - Last 7 days
  - Last 30 days
  - User-defined...

## Activities

You can access the workflow outbox in the overview tree in the
[Business Workplace](35-business-workplace-workflow-functions.md) using
**Workplace** → **Outbox**.
