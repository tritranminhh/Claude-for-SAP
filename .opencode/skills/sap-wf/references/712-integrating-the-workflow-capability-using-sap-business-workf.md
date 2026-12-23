# Integrating the Workflow Capability Using SAP Business Workflow
Source: https://help.sap.com/docs/ABAP_PLATFORM_NEW/a602ff71a47c441bb3000504ec938fea/06efe6233d6f49e7ab6231c7627a1254.html?locale=en-US&version=202510.001

There’s a generic standard task to integrate the `workflow capability within the SAP Workflow Management service`
into SAP Business Workflow.

## Prerequisites

You have executed the initial setup for integrating workflows of the `workflow capability` with the SAP Business Workflow as described in [Configuring the Workflow Capability Integration](705-configuring-the-workflow-capability-integration.md "You can enable the communication between your ABAP system and the workflow capability within the SAP Workflow Management service.").

## Procedure

1. [Preparing the Integration of the Workflow Capability](683-preparing-the-integration-of-the-workflow-capability.md "To integrate workflow capability within the SAP Workflow Management into SAP Business Workflow, there is the generic standard task TS77408500.")
2. [Adjust the Task Container](684-adjust-the-task-container.md)

## Results

This new task behaves like a background task, but it stays in status STARTED until a completion event is sent from
the `workflow capability` back to the ABAP system.
