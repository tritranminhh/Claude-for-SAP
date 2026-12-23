# Task Analysis
Source: https://help.sap.com/docs/ABAP_PLATFORM_NEW/a602ff71a47c441bb3000504ec938fea/4f2445ebb4a118c5e10000000a421937.html?locale=en-US&version=202510.001

## Use

Task analysis enables you to display an overview of the defined
tasks with their dependencies and relationships.

> **Note**
>
> Task analysis provides information from the environment of the task definition and workflow definition. You do not receive runtime information.

## Features

**Tasks in workflows**

You can use this function to create a list of all workflows in which a particular task is used as an activity.

The following are displayed:

- Client
- Task
- Version
- Step
- Step name

You can double-click on an individual step in this list to go to the quick view of the
[Workflow Builder](147-workflow-builder.md).

For information about the functions in the list, see the documentation on the
SAP List Viewer.

> **Note**
>
> The use of a
> decision task in a
> **user decision** is not recognized.

**Task profile**

An
**activity profile** and the organizational authorization for executing and starting tasks are determined starting from an organizational object (work center,
job,
position,
organizational unit, or user). The basis for this analysis is the assignment of
possible agents for the individual tasks.

You can choose whether you display the list with or without the organizational structure. You can switch between the two views using
**Other Representation**. You can go to maintenance of the tasks displayed by double clicking.

## Activities

To access this function, choose
**Tools** → **Business Workflow** → **Development** → **Reporting** → **Task Analysis** → **...**.

Use the F4 input help for all the entries required.
