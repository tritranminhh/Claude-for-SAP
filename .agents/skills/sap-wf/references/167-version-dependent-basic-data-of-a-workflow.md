# Version-Dependent Basic Data of a Workflow
Source: https://help.sap.com/docs/ABAP_PLATFORM_NEW/a602ff71a47c441bb3000504ec938fea/4f307c0684422787e10000000a42189d.html?locale=en-US&version=202510.001

## Use

You can process the basic data of the workflow definition by selecting
**Basic Data** (
) in the Workflow Builder. The version-dependent basic data only to the current version of the workflow definition.

## Features

**Control Tab Page**

[Control](168-control-tab-page.md) tab page

**Workflow settings tab page**

This tab page shows the current uses of the workflow. You can specify whether your workflow is a checklist, a review workflow, or an insertable ad hoc workflow. The workflow system sets all the other indicators automatically.

**Agents tab page**

Here you define the system administrator for this workflow. If you do not specify an administrator, the relevant entry in the
**SAP Business Workflow** IMG is used instead. You edit this entry in the IMG by choosing
**SAP Web Application Server** → **Business Management** → **SAP Business Workflow** → **Basic Settings (Workflow System)** → **Maintain Administration Data for Workflow Builder**. If no entry is also available there, the workflow initiator becomes the system administrator of the relevant workflow.

You can also define a standard recipient for all missed deadlines. This party is notified if the following apply:

- The workflow definition is used as a subworkflow.
- A monitored deadline is activated in the step definition, but no recipient is entered.

For more information, see
[Defining Responsibilities](187-defining-responsibilities.md).

**Reviewer tab page**

Here you can enter a review workflow if the execution of this workflow is to be checked by a user authorized to do so. This can start the review workflow from the graphical workflow log and thus, for example, create attachments in the workflow to be checked. The workflow entered must be marked as the review workflow in its basic data. For more information, see
[Review Workflow](95-review-workflow.md).

For more information, see
[Defining Responsibilities](187-defining-responsibilities.md).

**Notification Tab Page**

Here you define the message recipient for completion of the workflow. This party is notified if the workflow is used as a subworkflow and there is no recipient specified in the task definition. Upon completion of the workflow, the text you can edit here is sent as an e-mail.

> **Note**
>
> A change to this text is valid for all versions. You can also edit this text in the version-independent basic data on the
> **Description** tab page.

**WebFlow Tab Page**

See
[WebFlow](169-webflow-tab-page.md).

**Events Tab Page**

Here you can define
events for objects of the workflow, for which the following reactions are possible:

- The workflow is terminated and set to status
  **Logically deleted**.
- All conditions for starting and ending a work item are rechecked.
- The workflow is terminated and set to status
  **Logically deleted**. The workflow is then restarted. The current values of the canceled workflow are entered as import elements in the workflow container.
- The recipients of all the work items that have not been terminated are redefined, and the rules for determining agents are repeated.
- A wait step can wait for the event as an event receiver
- A local event is triggered

**Local events tab page**

Here you can define local events. A local event only exists within the Workflow. You can use local event as a kind of "signal" to control the Workflow, for example, to synchronize parallel Workflow branches or to start a
[Local Workflow](https://help.sap.com/docs/ABAP_PLATFORM_NEW/a602ff71a47c441bb3000504ec938fea/4f3a133760a818c9e10000000a42189e.html?locale=en-US&version=202510.001).

A local event can be the following:

- An exception that is triggered by a
  [process control](308-process-control.md) step.

  You define the exception handler in the
  [Block](https://help.sap.com/docs/ABAP_PLATFORM_NEW/a602ff71a47c441bb3000504ec938fea/4f3b3b2daf1918cae10000000a42189e.html?locale=en-US&version=202510.001).
- A local event that is triggered by an
  [event creator](294-event-creator.md) step or an event.

  You can use a local event to start a local Workflow. Furthermore, a
  [wait step](297-wait-step.md) can wait for a local event.

**Tab Page Programming Exits**

See
[Programmer Exits](170-tab-page-programming-exits.md).

**Properties Tab Page**

You can enter freely definable text here and assign it a value. You can use these properties in your programmer exits.

SAP also provides Workflow system settings whose names are fixed. For this, you can only edit the values. Thus the workflow runtime can be controlled or provided with additional data. The length of the value is unrestricted.

**Tab Page Tasks**

On this tab page you define the tasks for the ad-hoc anchor. These tasks are valid for all ad-hoc anchors of the Workflow.

**Technical information tab page**

General data about the workflow is displayed here. The version number of the version being processed in the original development system is displayed in the
**Original Version** field. If a workflow is transported into another system, in which workflows are already running for this definition, the version numbers are reconciled.

**Change Data Tab Page**

This displays all the data for entering, changing, and activating the workflow definition.
