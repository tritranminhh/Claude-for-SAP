# Copying Selection Tasks
Source: https://help.sap.com/docs/ABAP_PLATFORM_NEW/a602ff71a47c441bb3000504ec938fea/4f3df64370421617e10000000a42189b.html?locale=en-US&version=202510.001

## Context

The wizard uses the SAP task `TS30200146` as the selection task. If you want to use a different task, create it as a copy of the SAP task.

> **Note**
>
> The task refers to the [object type WF\_TASK](463-object-type-wf-task.md).

## Procedure



1. Copy the SAP task `TS30200146`.

   For more information, see [Creating and Maintaining Tasks](327-creating-and-maintaining-tasks.md).
2. Open the task in change mode and make your changes.

   > **Note**
   >
   > Select **No** if the system asks whether missing elements should be taken from the object method.
3. Go to the Workflow Builder and use the wizard to insert dynamic agent assignment into your workflow definition.
4. Open the step definition of the activity **Selection of agents for subsequent task** created by the wizard.
5. Go to the binding editor and note the binding created by the wizard.
6. Replace the SAP task `TS30200146` used by the wizard with your copy.
7. Define the same binding for the new task as the one the wizard created for the SAP task `TS30200146`.
