# Dynamic Columns for the Business Workplace
Source: https://help.sap.com/docs/ABAP_PLATFORM_NEW/a602ff71a47c441bb3000504ec938fea/4f29bee94e23113ee10000000a42189d.html?locale=en-US&version=202510.001

## Use

Up to six columns in the workflow inbox of the
[Business Workplace](35-business-workplace-workflow-functions.md) can be filled on a task-specific basis with contents that are determined dynamically at runtime.

The standard functions for filtering, sorting, and grouping are available in these columns.

You can compare this with
[Selectable Columns for the Business Workplace](62-selectable-columns-for-the-business-workplace-workflow.md).

## Features

If you want to include one of the "dynamic columns" into the workflow inbox display, you must specify an element from the task container for each task, from which the content of the column is established at runtime.

> **Note**
>
> Work items that belong to different tasks are then also displayed with different information. Work items belonging to tasks that are not used for these functions are displayed as empty entries.
> You can define individual layouts for all folders of the grouping
> **Grouped by task** in the workflow inbox. This avoids displaying empty or incorrect content in the dynamic columns.

## Activities

The column contents are maintained via
**Tools** → **Business Workflow** → **Development** → **Definition Tools** → **Worklist Client** → **Dynamic Columns for Worklist**.

> **Note**
>
> You can also define the column headers. The column headers are displayed if all the work items displayed in the Business Workplace refer to the same task.
