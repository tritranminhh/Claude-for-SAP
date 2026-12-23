# Forks
Source: https://help.sap.com/docs/ABAP_PLATFORM_NEW/a602ff71a47c441bb3000504ec938fea/4f337db3af9e553fe10000000a421937.html?locale=en-US&version=202510.001

## Use

You use a
fork in a workflow definition when the business process can be continued by several users at the same time. You can also configure the fork in such a manner that not all branches have to be processed.

In the workflow definition, the start of a fork is shown with the symbol
and the end with
.

## Integration

In addition to this explicitly-modeled parallelism, there is also table-driven, dynamic parallel processing and the work queue. For more information, see
[Implementation Options for Parallel Processing](225-implementation-options-for-parallel-processing.md).

## Features

You can create any number of branches in a fork. All branches of the fork flow into a
. When one branch of a fork reaches this
**join operator** at runtime, the end conditions are checked.

The system checks whether the number of branches processed agrees with the number of branches required as specified in the definition. The system then checks whether a condition produces the result true.

If one of the end conditions is fulfilled, any existing work items of the fork are set to status
**logically deleted**, and the workflow is continued after the
**join operator**.

> **Note**
>
> The individual branches of a fork should be functionally independent.

## Activities

To define a fork, you specify the number of parallel branches required with the step name. The fork, consisting of the
**start operator**, the branches each with an undefined step and the
**join operator**, is inserted into the workflow definition.

> **Note**
>
> If you set the indicator
> **Not in Workflow Log**, the fork and all the steps it contains, will not be shown in the Workflow log.

To define the termination of the fork, you enter the number of branches required and the condition. For more information about conditions, see the
[Condition Editor](180-condition-editor.md).

If you make no entry for the number of branches required, the system takes the number of branches.

> **Note**
>
> You can transfer an existing modeled block into a fork as a new branch as follows:

- Copy or cut the block.
- Select and choose
  **Paste block** in the context menu.
