# Work Item Selection
Source: https://help.sap.com/docs/ABAP_PLATFORM_NEW/a602ff71a47c441bb3000504ec938fea/4f29294d82d7559fe10000000a42189e.html?locale=en-US&version=202510.001

## Use

This function can be used to select and display work items of all types according to various criteria.

The option of finding work items using the selection report is intended primarily as a tool for workflow system administrators. In particular, you can use this function for "lost" work items that do not appear in any
[workflow inbox](63-workflow-inbox.md) or not in the expected inbox.

> **Note**
>
> If you want to program your own work item selections or evaluations, use only the view
> `SWWVPUBLIC` for selection. This view contains all the released header data of a work item.

## Features

**Selection Conditions**

ID

Sequence number of a work item, which is assigned automatically by the
work item manager. If you know the ID of the work item (for example from a message), you enter it here.

> **Note**
>
> If you enter an ID as a selection criterion, the system ignores all other selection criteria.

Type

Status

Priority

For more information on the previous selection criteria, see
[using work items](36-using-work-items.md).

Task

ID of the
[task](326-tasks-and-task-groups.md) or of the workflow is represented by the work item.

> **Note**
>
> The task ID must be appropriate to the work item type selected.
> Work item of type
> `W` represents tasks (ID
> `TSxxxxxxxx` or
> `Txxxxxxxx`).
> Work item of type
> `F` represents tasks (ID
> `WSxxxxxxxx` or
> `WFxxxxxxxx`).

Task Groups

ID of
task groups that contain the tasks and workflows for which work items are to be searched for.

Creation date, creation time

Restriction of selecting work items to a pre-determined time. If you define a date window, the entries are reset at generation time. In addition to the date window, define a date window so that both entries are considered in the evaluation.

> **Note**
>
> When specifying periods, ensure that the second entry is later than the first. For example, do not use periods such as "from
> `13:05:00` to
> `00:00:00`".

Set the
**activate** indicator if the hit list is also to contain the columns
**number** of the workflow definition,
**version of the workflow definition**,
**workflow administrator**, and
**executed by**.

**Functions on hit list entries**

The selection report displays the work items found in a hit list. The
SAP List Viewer is used to display the hit list.

Application toolbar functions

-:

  With this you update the hit list.
-:

  You use this function to take you to the
  [work item display](64-work-item-display-standard-view.md).
-:

  This function takes you to the
  [workflow log](68-workflow-log-standard-view.md).
-:

  You use this function to take you to the
  [work item container](589-displaying-the-work-item-container.md).
-:

  This function takes you to the display of the underlying task of the work item.

Functions accessible by double-clicking

By double-clicking on an entry in the hit list, you can go:

- To the
  [work item display](64-work-item-display-standard-view.md) if the entry is not a workflow work item (type F).
- To the
  [workflow log](68-workflow-log-standard-view.md) of a workflow if the entry is a workflow work item (type F).

Other functions by choosing Edit > Work item >....

Only the functions shown here can be executed in the work item selection.

- **Executing Work Items**

  With this you can execute the work item selected.
- **Technical Data**

  With this you can display the additional technical data for the work item selected.
- **Activate/deactivate workflow trace**

  With this you activate/deactivate the
  [workflow trace](534-workflow-trace.md) for an individual work item.

  Use this type of call if a workflow has already been started.

## Activities

To execute work item selection, choose
**Tools** → **Business Workflow** → **Development** → **Utilities** → **Work Item Selection**.

You start the selection by choosing
**Program** → **Execute**.
