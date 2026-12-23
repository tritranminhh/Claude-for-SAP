# Work Item Display: Standard View
Source: https://help.sap.com/docs/ABAP_PLATFORM_NEW/a602ff71a47c441bb3000504ec938fea/4f2a13e4907918c4e10000000a421937.html?locale=en-US&version=202510.001

## Use

The objective of the work item display is to display all the information and activities that are relevant to an end user in the environment of the displayed work item in a clear and concise manner.

## Integration

A [technical work item display](67-work-item-display-technical-view.md) with additional information is available for work items.

The standard view of the work item display can be shown with or without ActiveX.

You make the setting for the display variant of the work item display used as standard in your [personal workflow settings](55-personal-settings.md).

## Features

The **work item display** specifically for displaying the dialog work items. It contains details about deadlines, statuses, agents, attachments and linked objects for a work item.

The work item display is spread across the following tab pages.

- [Tab Page Basic Data](65-tab-page-basic-data.md)
- [Tab Page Available Objects](66-tab-page-available-objects.md)

**Functions on the application toolbar**

The following list contains all possible functions that can be available for a work item. Depending on the workflow definition, work item type and status, only the functions that can be executed are displayed or a work item.

With this you can execute a work item that has either the status **ready** or the status **in process**.

When a dialog work item is executed, the object method to which the task for this work item refers is executed.

When a missed deadline work item is executed, the most important information is displayed via the monitored work item.

If a return value was returned to the workflow system when the work item is executed by the executing method, you can display it.

With this you can forward the work item to other users. For more information, see [Forwarding Work Items](80-forwarding-work-items.md).

With this you can resubmit the work item at a later date. For more information, see [Workflow Resubmission](85-workflow-resubmissions.md).

End Resubmission

With this you can replace the work item in the resubmission back in your workflow inbox. At the same time, the work item is set to the status **Reserved** whereby it only appears in your workflow inbox.

With this you change the priority of the work item. For more information, see [change priority](78-changing-priority.md).

With this all the deadlines of the work item are displayed and you can change them. For more information, see [deadline changes](73-changing-deadlines.md).

Display

With this you can display the work item attachments. For more information, see [Attachment Management](74-managing-attachments.md).

Create

With this you can create a work item attachment. For more information, see [Attachment Management](74-managing-attachments.md).

Reserve

With this you can reserve a dialog work item with the status **ready** for processing. This work item can thus no longer be executed by the usual recipient of the work item. The status of the work item changes from **ready** to **reserved**.

Replace

With this you can make a work item, that you have reserved for processing, available to all recipients for processing again. All recipients can execute the work item again. The status of the work item changes from **reserved** to **ready**.

With this you can reject processing of a work item. For more information, see [reject execution](75-rejecting-execution.md).

Set to done

With this you can complete a work item that has to be explicitly completed. For more information, see [set work items to done](83-setting-work-items-to-done.md).

Query

With this you send a mail to a user. For more information, see [send mail](71-sending-mails.md).

Log

You use this function to go to the view of the relevant workflow log. For more information, see [workflow log](68-workflow-log-standard-view.md).

Graphic

: You use this function to go to the view of the relevant graphical workflow log. For more information, see [graphical workflow log](70-graphical-workflow-log.md).

**Additional functions in the menus**

Work item —> Create link

You use this to create a link to the work item in the folder or your Business Workplace. For more information, see [create link](79-creating-links.md).

Goto -> Processor

This provides you with an overview of the following users:

- Users who have the work item in their workflow inbox
- Users who are potentially allowed to execute it
- Users who are explicitly excluded from execution

For more information, see [agent display](72-displaying-agents.md).

Goto -> Methods

You can use this to execute secondary methods of the step that the work item refers to.

Goto -> Workflow Description

This provides you with a description of the workflow that the work item belongs to.

Extras —> Display Task

This provides you with the definition of the task or workflow that the work item refers to. For more information on the task definition see [definition of a task](189-definition-of-task.md) and for workflow definition see

[definition of a multistep task](329-definition-of-a-multistep-task.md).

Extras —> Technical Data

This provides you with further technical details for the work item displayed, for example the work item ID or the ID of the superordinate work item.

Extras —> Organizational Assignment

For more information, see [Organizational assignment](56-organizational-assignment-of-a-user.md).

## Activities

The work item display is displayed in the following ways:

- From the Business Workplace by selecting a work item and choosing.
- From the workflow log by double-clicking on one of the entries for a step.
- From the [work item selection](609-work-item-selection.md) by selecting an entry and choosing.
