# Workflow Log: Technical View
Source: https://help.sap.com/docs/ABAP_PLATFORM_NEW/a602ff71a47c441bb3000504ec938fea/4f299c040e6a02e3e10000000a42189e.html?locale=en-US&version=202510.001

## Use

The workflow log contains all the information about
**one** workflow that is being executed. There are different views of the workflow log that you can choose from.

The technical view is intended for workflow system administrators, in particular.

## Integration

You can switch to the following views from the technical view:

- [Workflow Log: Standard View](68-workflow-log-standard-view.md)
- [Graphical Workflow Log](70-graphical-workflow-log.md)

## Features

The technical view comprises three areas:

- Steps
- Details
- Tab pages for deadlines, messages, and so on

**Steps**

Under Steps in this part of the window, you can see the
**steps** of the workflow displayed in a hierarchical structure.

Steps that are arranged in parallel in the workflow definition are shown as parallel branches in the hierarchical structure view.

In the structure view, each processing of a loop is represented by a node. By expanding the node, you can display all the steps that were executed in the loop.

**Details**

This part of the window displays details about the selected step, for example, ID, description, and status.

To display the agent of the step, choose the icon with the quick info
.

**Tabs**

The tab pages contain further information about the selected step in each case:

- Step Chronicle: Used for error analysis in particular. After execution, displays all methods that were executed for the step, as well as the actual agent and the status.
- Deadlines: If a deadline is missed, the tab page header displays a symbol to indicate this.
- Task Description: Displays the description of the task on which the step is based.
- Container: Displays the container of the selected step.
- Messages: Messages: Displays all messages for the execution of the step (error and success messages).

## Activities

1. To make the technical view the default view, select
   **Technical View** in your personal workflow settings.

   If you have a different view set as the default, you can switch to the technical view from this view.
2. To call the workflow log from the Business Workflow Workflow Inbox or from the administration functions for workflows, choose with the quick info
.
