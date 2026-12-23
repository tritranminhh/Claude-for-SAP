# Control Tab Page
Source: https://help.sap.com/docs/ABAP_PLATFORM_NEW/a602ff71a47c441bb3000504ec938fea/4f32284f151f5540e10000000a421937.html?locale=en-US&version=202510.001

## Use

With the specifications you make on this tab page, you define:

- Which decision task is used.
- How the user decision is presented.

## Activities

Make the following settings:

**Task**

A
decision task must be entered in this field. You should only use another decision task if you want to restrict the selection of
possible agents or use another decision text. Select
to create a new decision task based on the SAP task. For more information, see
[Creating Decision Tasks](259-creating-decision-tasks.md).

The properties and task description of the chosen task are displayed. The task description is displayed to the decision-maker as a decision text at runtime.

**Binding**

Process the binding between task container and workflow container. This is necessary if the agent is to create a document that is based on a template as an attachment, and if text variables are used in the task description. To do this, select
. For more information, see
[Binding Definition for Decision Tasks](260-binding-definition-for-decision-tasks.md).

**Template for attachments**

You can determine a container element in the workflow container to contain a template for creating an attachment. If an attachment is created during execution of the step, the user receives the template and can add to it.
