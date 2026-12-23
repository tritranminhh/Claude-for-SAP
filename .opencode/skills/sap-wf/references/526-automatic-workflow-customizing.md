# Automatic Workflow Customizing
Source: https://help.sap.com/docs/ABAP_PLATFORM_NEW/a602ff71a47c441bb3000504ec938fea/4f25999fe85a18c3e10000000a421937.html?locale=en-US&version=202510.001

## Use

You can use this function to carry out the activities necessary for executing the workflow, and to check the current status of workflow customizing.

## Integration

Automatic Customizing does not cover all areas of Workflow Customizing. For example, it does not cover
[maintaining the organizational plan](14-organizational-plan.md) or customizing
[standard tasks and workflow templates](14-organizational-plan.md).

## Features

Automatic workflow Customizing is made up of several areas:

- In the
  **Runtime** area, all activities are executed that are necessary for the execution of workflows.
- In the
  **Definition Time** area, activities are executed that are necessary for a smooth modeling of workflows.
- In the
  **Maintain Additional Settings and Services** area you find activities that are needed to use specific
  [special functions](87-special-workflow-functions.md) of the workflow.
- The area
  **Classify Tasks as General** has various sub-areas in which tasks of a function area can be set to
  general.

The activities checked automatically upon calling are displayed. The result of the check is shown with a graphical symbol. The overall result of the check of an area is also assessed.

If an activity is shown as having errors, execute
**Automatic Customizing**. To go directly to maintenance of the relevant activity, select
.

**Automatic Customizing**

Automatic Customizing covers all the activities that concern the
**technical basic settings**. The following standard settings are amongst those made:

- Configuring a client-specific RFC destination

  The workflow runtime required the RFC destination
  **WORKFLOW\_LOCAL <Mdt.>** based on the user
  `WF-BATCH`.

  Therefore, first create a user
  `WF-BATCH` of type
  **Background** and assign it the authorization profile
  **SAP\_BC\_BMT\_WFM\_SERV\_USER** according to SAP Note 1251255. If you then execute this customizing activity you only need to enter the password for
  `WF-BATCH`.

  Note:

  1. If the user
     `WF-BATCH` does not yet exist, then it is created automatically as part of this customizing activity. In this case the authorizations of your own user are transferred to it (
     `SY-UNAME`).
  2. To make it possible for the workflow system to work without errors, ensure that the user
     `WF-BATCH` has the basis profile
     **SAP\_BC\_BMT\_WFM\_SERV\_USER** as well as the application authorizations.
- Scheduling all background jobs for the workflow system
- Setting an active plan version

  The active plan version is set to
  `01`, provided an active plan version has not been maintained.
- Classifying SAP tasks and SAP workflows as
  **general tasks**.

  The generic decision task (standard task for user decision) and other tasks that are used in the SAP workflows that are supplied are classified as "general tasks". Some SAP workflows can also be classified as
  **general**.
- Maintaining a workflow system administrator

  If no workflow system administrator has been maintained yet, your user name (the current
  `SY-UNAME`) is entered as the system administrator.

After
**automatic customizing**, carry out the following tests.

**Start verification workflow**

Select
to start a workflow that tests some of the basic functions of the runtime system. Follow the instructions on the screen.

**Test event linkages**

Select
to carry out a consistency check for existing event linkages.

## Activities

You can access this function by choosing
**Tools** → **Business Workflow** → **Development** → **Utilities** → **Automatic Workflow Customizing**.
