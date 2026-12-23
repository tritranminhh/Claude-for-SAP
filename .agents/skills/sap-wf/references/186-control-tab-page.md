# Control Tab Page
Source: https://help.sap.com/docs/ABAP_PLATFORM_NEW/a602ff71a47c441bb3000504ec938fea/4f33792c33bb2b93e10000000a42189e.html?locale=en-US&version=202510.001

## Use

With the specifications you make on this tab page, you define:

- Which task is executed in this activity
- Who is responsible for processing the activity

When you define a new activity, you must make entries about the task. This supplements entries on the tab page
**Outcomes**.

## Activities

Make the following settings:

**Task**

Define the task to be executed or the workflow to be called. In the F4 input help, you can search for tasks and workflows by:

- Parts of names
- The application component assigned
- The method used, (for tasks)

Select
if no suitable task exists yet. For more information, see
[Definition of a Single Step Task](189-definition-of-task.md).

A workflow entered here can always be started. The possible agents of the workflow are not checked when starting.

> **Note**
>
> If you enter another task in an existing step definition, the outcomes of the original task are
> **not** assigned automatically to the outcomes of the newly entered task. You are requested to assign the selected outcomes of the new task to the outcomes of the original task. Superfluous outcomes and the corresponding branches of the workflow definition are deleted.
> The system creates new branches in the workflow definition for additional or unassigned outcomes of the new task.

The
**properties** and
**descriptive text** of the selected task are displayed. However, you can only maintain these within the task definition.

**Binding**

Process the
**binding** between task container and workflow container. When you enter a task for the first time, the system proposes the following:

- New container elements for the workflow container.
- A binding definition

You decide whether you want to accept the proposal in full or in part. To process the binding later, select
. For information, see
[Rule-Based Proposal for Binding Definitions](336-rule-based-proposal-for-binding-definitions.md).

> **Note**
>
> Even if you reject the proposal at first, you can define the binding automatically at a later date. Select
> for this.

**Agent**

You process the
responsible agents and

the
excluded agents for this step if you are referencing a dialog task. These specifications only apply to this step and complement the specifications on organizational responsibility for the task. More information:

[Defining Responsibilities](187-defining-responsibilities.md).
