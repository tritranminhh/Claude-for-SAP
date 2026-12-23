# Executing Workflows with Ad Hoc Agent Assignment
Source: https://help.sap.com/docs/ABAP_PLATFORM_NEW/a602ff71a47c441bb3000504ec938fea/4f3715c8f5d95541e10000000a421937.html?locale=en-US&version=202510.001

## Use

The ad hoc agent assignment is performed at the start of the workflow. The user who started the workflow can perform an ad hoc agent assignment for steps that have not yet been completed at any time while a workflow is running.

## Procedure

**Ad hoc agent assignment at the start of a workflow**

1. Choose
   **Tools** → **Business Workflow** → **Development** → **Runtime Tools** → **Start Workflow**.

   This displays the screen
   **Start Workflow**.
2. Select the workflow to be started.

   If this is an ad hoc workflow, input fields are displayed for agents in the lower part of the preview area.
3. Assign the relevant users to the individual steps.

**Changing the ad hoc agent assignment while a workflow is running**

> **Note**
>
> Only the user who started the workflow can change the assignment during execution.

1. Open the workflow outbox in your Business Workplace.
2. Select the workflow for which you want to change the ad hoc agent assignment.
3. Select
   to change the agent assignment.

   This displays the dialog box
   **Ad hoc change of workflow agents**. If a step has already been completed, the
   actual agent is displayed. For steps that have not yet been completed, the assigned recipients are displayed.
4. Change the agent assignment.

## Result

The workflow is executed with the new agent assignment. If you change the agent assignment for a step that is already being executed, the work item is forwarded from the old to the new actual agent.
