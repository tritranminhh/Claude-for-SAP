# Executing Together
Source: https://help.sap.com/docs/ABAP_PLATFORM_NEW/a602ff71a47c441bb3000504ec938fea/4f2bba98ba2018c6e10000000a421937.html?locale=en-US&version=202510.001

## Use

Different work items can be selected and executed together. This function is only available for
Dialog Work Items.

> **Note**
>
> The work items do not necessarily have to belong to the same workflow.

## Prerequisites

Executing work items together must be activated in the
[Personal Workflow Settings](55-personal-settings.md).

The method that is linked to the work items to be executed together must be specifically implemented. For more information, see
[Creating a Method to Execute Work Items Together (BOR)](389-creating-method-to-execute-work-items-together-bor.md).

## Features

If the flag
**Transfer execution to other work items possible** is not set, all selected work items are executed in sequence.

If the flag is set, the workflow system checks the selected workflows. All work items for which "Executing together" is not supported are offered for execution in sequence.

The remaining work items are grouped as follows:

1. Grouping by task:

   All work items that refer to the same task can be executed together.
2. Grouping by user decision (work item refers to task
   `TS0008267` or a copy of it)

   All work items for user decisions that refer to the generic decision task (
   `TS00008267`) or a copy of it, are also grouped. Only work items that refer to the same step in the same workflow version can be executed together.

   > **Note**
   >
   > **Example**
   > All work items that refer to step
   > `000011` (type
   > **User Decision**) of the Workflow
   > **User Decision with 3 alternatives** (
   > **WF\_Verify002**/
   > `WS70000613`) in version
   > `0000`, can be executed together.

One work item from each group is offered to the user for processing. The workflow system then asks whether the result of the execution is to be transferred to the other work items in the group. If the user confirms this, the remaining work items in the group are executed automatically. If the user does not confirm, they have to execute the remaining work items in the group manually.

## Activities

Select the work items that you want to execute together, Then choose
.
