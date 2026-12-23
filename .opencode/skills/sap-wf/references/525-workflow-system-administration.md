# Workflow System Administration
Source: https://help.sap.com/docs/ABAP_PLATFORM_NEW/a602ff71a47c441bb3000504ec938fea/4f2506c38bfb18c4e10000000a421937.html?locale=en-US&version=202510.001

## Use

The administration of the workflow system consists of several functions that can be split up into the following categories:

- [Workflow Runtime](528-workflow-runtime-administration.md)
- [Event Manager](535-event-manager-administration.md)
- Workflow Definition Time
- WebFlow

## Prerequisites

**Customizing**

The following assumes that you have already executed [automatic workflow Customizing](526-automatic-workflow-customizing.md).

Bear in mind [task-specific Customizing](527-customizing-for-tasks-and-workflows.md) if you want to use SAP workflows or SAP tasks See the documentation for the

[Workflow Scenarios in Applications](621-workflow-scenarios.md)

## Features

If you, as workflow system administrator, need an alternative way of accessing SAP Business Workflow functions, you can use the relevant transaction code. For an overview, see [Important Transaction Codes](615-important-transaction-codes.md).

**Workflow Definition Time**

Workflow Builder basic settings

Here you can maintain:

- The standard system administrator for all workflows

  This entry is used if no system administrator is saved for a workflow.
- The task executed in a user decision.

  If you create a step of the type **user decision** in a workflow definition, the task entered here is used in the step definition. This setting does not change any existing step definitions. It only affects new steps.
- Presetting for time unit for deadline monitoring
- Proposal for persistence profile

  Here you choose the persistence profile to be proposed as standard when creating a new workflow. For more information, see [Maintaining Tab Page Control of Version Dependent Basic Data](168-control-tab-page.md).

**WebFlow**

Customizing Web server

You can use this function to specify the Web server that is configured for your SAP System. For more information, see [Configuring the Web Server](591-defining-the-web-server.md).

Display XML documents

You can use this function to [search for and display XML documents](590-displaying-xml-documents.md). To find the function, choose **Tools** → **Business Workflow** → **Reporting** → **WebFlow**.

## Activities

You can access all the workflow system administration reports described by choosing **Tools** → **Business Workflow** → **Development** → **Administration**.
