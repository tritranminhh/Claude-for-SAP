# Creating Steps
Source: https://help.sap.com/docs/ABAP_PLATFORM_NEW/a602ff71a47c441bb3000504ec938fea/4f3353968e565540e10000000a421937.html?locale=en-US&version=202510.001

## Use

You create a step in a workflow definition, for example, to execute a task or to control the workflow. A step is always created in a block. This block contains at least this step and its defined outcomes.

## Procedure

You can create a new step in the workflow definition by either changing an undefined step, or creating a new step between two existing nodes.

**Changing undefined steps**

1. Open the dialog box **Step Selection** by double-clicking on the undefined step.
2. Choose a step type.

**Creating new steps**

1. In the workflow area, select a step or an outcome. Consider the [positioning rules](150-positioning-rules-for-new-steps.md) for new steps.
2. Choose Create in the context menu. The dialog box Step Selection opens.
3. Choose a step type.

**Inserting tasks from the object area**

You can insert a task or workflow displayed in the tray **My workflows and tasks** into the workflow definition as an activity.

1. In the workflow area, select a step or an outcome. Consider the [positioning rules](150-positioning-rules-for-new-steps.md) for new steps.
2. In the object area, select the task or workflow that you want to insert.
3. In the context menu, choose Include as activity.

   > **Note**
   >
   > When you have selected a workflow, you can also choose **Include workflow definition**. The steps of the selected workflow definition are then inserted.

## Result

If you have created a new step, a step of the chosen step type is inserted at the chosen position/replaces the undefined step. You go directly to the step definition.

> **Note**
>
> Depending on the settings in the Workflow Builder options, additional undefined steps are inserted for some steps in the workflow definition.

For more information, see [Step Types and Their Symbols](174-step-types-and-their-symbols.md).

If you have inserted a task or workflow from the object area, an activity that refers to the chosen task or workflow is inserted into the workflow definition.

> **Note**
>
> The binding is created automatically by the system and you can adapt it to suit your requirements.
