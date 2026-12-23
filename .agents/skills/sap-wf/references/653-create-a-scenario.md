# Create a Scenario
Source: https://help.sap.com/docs/ABAP_PLATFORM_NEW/a602ff71a47c441bb3000504ec938fea/b165e920c17c41c3bfca109f2c92915e.html?locale=en-US&version=202510.001

In a scenario, you define artifacts that can be reused to create a process definition or modify a process instance.

## Prerequisites

- `SAP Business Workflow` is enabled. See [Automatic Workflow Customizing](526-automatic-workflow-customizing.md).
- You have the following authorizations:
  - To execute the scenario editor, the authorization to call transaction SWDD\_SCENARIO.
  - In the test environment, the authorization for transaction code SWUS
  - To deliver the scenario, the authorizations to create transport requests.

## Context

The artifacts you define are:

- Workflow steps

  - Dialog steps: workflow tasks that are processed in an end user's inbox
  - Background steps, that is, system tasks
- Agent rules to determine the processors of a workflow task.
- Conditions to decide whether a workflow or a step in a workflow is started.

## Procedure

1. To open the scenario editor, enter transaction code SWDD\_SCENARIO.

   If you start the scenario editor the first time, you automatically get a new scenario. If you have already created a scenario,
   then it starts with the most recently maintained scenario definition.
2. To create a new scenario, choose **Create New Workflow** from the toolbar. If the function is not available,
   ensure that you are not on a detail screen.
3. Create a leading object.

   Each scenario needs a leading business object. This object contains the business data and is passed on through to all
   activities within the scenario. A business object type is the representation of a business entity in an SAP system, for
   example, an employee or a sales order. The business object type encompasses both the functions (in the form of methods) and
   the data (in the form of attributes) of this entity. Object types from the Business Object Repository (BOR) or ABAP classes,
   which implement the interface IF\_WORKFLOW, are supported.

   1. To create a new container element, double-click in Scenario Context (Workflow Container) section on the lower left
      side.
   2. Provide a name and a short description, and select an object type.
   3. In the **Properties** tab, mark the element as importing. This is required so that the element can be
      used as leading object.
4. Define the process data.

   The **Process Data** tab of the flexible block is the main configuration area for a scenario. The
   information maintained there represents the interface of the scenario.

   > **Note**
   >
   > Never change that data later on because this can invalidate running instances or affect the start of new ones.

   1. Configure at least the following information:
      - Abbreviation: The abbreviation is used in all workflow search functions.
      - Description: The description of the scenario is shown to the end user in the Manage Workflows Application.
        There, the business process expert can combine the steps that are created in the scenario editor into a
        workflow definition. Therefore, use a descriptive name so that the modeler can identify the use case for which
        the scenario has been defined.
      - Leading Object: Select the object that you created in the scenario context.
5. Close the details screen for the flexible block, and choose **Save**.
6. Optional: You can define pre-delivered content by importing a workflow as an XML file. This workflow is shown as pre-delivered
   content in the Manage Workflows app. It's active by default. To dissallow its deactivation, choose **Always
   Active** on the **Control** tab under **Pre-delivered Content**.

   Users of the Manage Workflows app cannot deactivate or replace the pre-delivered content but they can create additional
   workflows.
7. In the pop-up, assign a development package to the scenario definition, and save it.
