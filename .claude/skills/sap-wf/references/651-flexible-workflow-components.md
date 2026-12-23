# Flexible Workflow Components
Source: https://help.sap.com/docs/ABAP_PLATFORM_NEW/a602ff71a47c441bb3000504ec938fea/8827801c655c498d960af209bb59ce6e.html?locale=en-US&version=202510.001

Flexible workflow consists of components that together bring a simplified and yet powerful experience to the end user.

## Related Products

These include the workflow engine (runtime), workflow design-time tools, workflow monitoring tools, workflow administration tools, and the
workflow inbox, where end users can process workflow tasks.

## Workflow Scenario

A flexible workflow is based on a workflow scenario, which is developed using an SAP GUI-based application, the scenario editor. In the scenario
editor, the scenario developer defines artifacts that afterwards can be used by the business process expert to create a process
definition or modify a process instance. These artifacts include the following:

- Workflow steps, for example:

  - Dialog steps: Workflow tasks that are processed in an end user's inbox.
  - Background steps: (Technical) tasks that are processed by the system without user intervention.
- Agent rules to determine the processors of a workflow task.
- Conditions to define whether a workflow or a step in a workflow is started.

## Workflow Scenario Extensions

To extend workflow scenarios, you have the following options:

- Scenario Extensions

  You can extend the standard workflow scenarios by using BAdIs, for example:

  - Custom conditions
  - Custom agent rules available in the Responsibility Management framework
- Side-By-Side Extensions

  - Workflow Capability Within the SAP Workflow Management

    Flexible workflow offers an integration with the workflow capability. You can extend the workflow scenario to run a workflow in `SAP Business Technology Platform` (`SAP BTP`). The extension is exposed as a background step that
    can be part of a workflow definition. The background step starts a workflow instance in `SAP BTP` and waits for the service to call back with the
    result of the external process.
  - Process Visibility Capability Within the SAP Workflow Management

    Flexible workflow offers an integration with the process visibility capability. End users can then monitor the processes, track process
    performance, identify bottlenecks, and provide actionable insights, among others.

## Workflow Definitions

An instance of a workflow, and in particular of the workflow scenario, is always based on a workflow definition. The following types of
workflow definitions are available:

- Standard Workflow Definition

  When a workflow scenario is started, for example, by a start event registered in the scenario or through an API, then the
  workflow engine searches for a workflow definition to start. You create and activate these definitions in the Manage Workflows
  SAP Fiori app. When the selection occurs, exactly one workflow definition is started. The selection follows a defined order in
  Manage Workflows. If the workflow definition is active and its start conditions apply, it is selected and started. The
  scenario developer can deliver a predefined workflow definition.

  See [Manage Workflows](https://help.sap.com/docs/ABAP_PLATFORM_NEW/a602ff71a47c441bb3000504ec938fea/b5670aaaa2364a29935f40b16499972d.html?locale=en-US&version=202510.001).
- Ad-Hoc workflow definition

  An ad-hoc workflow definition is meant to be started only once - one workflow instance for one use case. It is modeled in a
  Fiori application object page in an embedded workflow component and started programmatically by calling an API.
- Workflow Template

  The definition of workflow templates enables the business process expert to use pre-defined process sequences (steps) while
  modeling an ad-hoc workflow definition. You can define workflow templates either in the Manage Workflow Templates SAP Fiori
  app or in an SAP Fiori application object page in an embedded workflow templates component.

  In the special use case, where a workflow definition must be defined and started more than once by selecting a specific
  definition, workflow templates can also be used. Once defined, they can be directly started by calling an API.

The artifacts defined in the workflow scenario are used when modeling all of these workflow definition types.
