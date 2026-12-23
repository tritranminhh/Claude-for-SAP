# Integrating the Workflow Capability Using SAP Business Workflow
Source: https://help.sap.com/docs/ABAP_PLATFORM_NEW/a602ff71a47c441bb3000504ec938fea/4455970895384139bd3bf7d9f13941a8.html?locale=en-US&version=202510.001

There’s a generic standard task to integrate the `workflow capability within the SAP Workflow Management service`
into SAP Business Workflow.

## Prerequisites

You have executed the initial setup for integrating workflows of the `workflow capability` with the SAP Business Workflow as described in [Configuring the SAP Build Process Automation Integration](688-configuring-the-sap-build-process-automation-integration.md "You can enable the communication between ABAP system and SAP Build Process Automation.").

## Procedure

1. [Preparing the Integration of the Workflow Capability](683-preparing-the-integration-of-the-workflow-capability.md "To integrate workflow capability within the SAP Workflow Management into SAP Business Workflow, there is the generic standard task TS77408500.")
2. [Adjust the Task Container](684-adjust-the-task-container.md)

## Results

This new task behaves like a background task, but it stays in status STARTED until a completion event is sent from
the `workflow capability` back to the ABAP system.
