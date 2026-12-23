# Definition of a Multistep Task
Source: https://help.sap.com/docs/ABAP_PLATFORM_NEW/a602ff71a47c441bb3000504ec938fea/4f3df90d70421617e10000000a42189b.html?locale=en-US&version=202510.001

## Use

A multistep task is a formal framework for a workflow definition. When you create a workflow directly in the Workflow Builder, the multistep task is created by the system.

Multistep tasks can be divided into workflow template and workflow tasks.

> **Caution**
>
> New multistep tasks must be created as workflow templates. Workflow tasks can no longer be created, but can be edited. There will be no functional enhancements for workflow tasks.

## Integration

**Reference to workflow definition**

A multistep task contains a reference to a workflow definition. The business activity described with the multistep task therefore usually covers several steps in what may be a complex arrangement. This is a major difference when compared with tasks.

**Multistep task as interface description**

A multistep task defines the formal framework for a workflow definition with the description of the interface. In addition to the reference to the workflow definition, the multistep task contains other information:

- Definition of the workflow container (interface description)
- Triggering events

![diagram](images/329-definition-of-a-multistep-task-img1.png)

## Features

The definition of workflow templates is spread across several tab pages.

- **Basic Data**
- **Description**
- **Triggering Events**
- **SAPphone**

  > **Note**
  >
  > Workflow tasks are defined on a screen without tab pages. But the activities to be carried out are the same.

## Activities

You should adhere to the following sequence when defining multistep tasks (and analyzing existing multistep tasks):

| What? | Where? |
| --- | --- |
| [Maintain abbreviation, name, and work item text](193-editing-names.md) | Tab page **Basic data** |
| [Defining Elements in Workflow Container](171-definition-of-the-workflow-container.md) | **Containers** |
| [Maintaining Triggering Events, if required.](197-creating-triggering-events.md) | Tab page **Trigger Events** |
| [Maintaining Description and Notification Texts](195-maintaining-task-texts.md) | Tab page **Description** |
| [Maintenance of Agent Assignment](194-maintenance-of-agent-assignment.md) | **Additional Data** → **Agent Assignment** → **Maintain** |
| [Maintaining Additional Data](200-maintenance-of-classification-and-lock-indicators.md) | **Additional Data** → **Classification** → **Change** |
| [Maintaining SAPphone Properties](201-maintenance-of-the-sapphone-property.md) | Tab page **SAPphone** |
