# Lesson 3: Creating Workflows
Source: https://help.sap.com/docs/ABAP_PLATFORM_NEW/a602ff71a47c441bb3000504ec938fea/4f304dda83c51617e10000000a42189b.html?locale=en-US&version=202510.001

## Use

To define the flow of the approval process in the system, create a workflow consisting of a workflow definition and a multistep task workflow template. If you create a workflow from the Workflow Builder, the system creates the required multistep task automatically.

## Prerequisites

You are in the Workflow Builder and an initial workflow definition is displayed.

## Procedure

**Create Workflow**

1. Choose.

   Enter the initial basic data for the workflow in the dialog box displayed.
2. Enter an **abbreviation** (of your choice) and a **name** (of your choice) for the workflow to be created.

   - **Abbreviation**: < **ini**`_ws`>
   - **Name**: < `Workflow: Notification of Absence (`**ini**`)`>
3. Choose.

   The **Create object directory entry** dialog box appears.
4. Choose **Local Object**.

   The system has now allocated an 8-digit number for your workflow. This number is made up of the 3-digit prefix number (a setting in Customizing) and a 5-digit number taken from a number range. This number together with the letters **WS** forms the workflow ID. Make a note of the ID so that you can later call the workflow more quickly.

   You return to the Workflow Builder. The workflow ID and the current status of the workflow are displayed in the information area.

**Entering the basic data for the workflow**

- Switch to the basic data of the workflow. Choose.

  The basic data for the workflow, divided into version-dependent and version-independent data, is displayed.

**Entering a workflow description**

1. Switch to the **Version-independent (task)** tab page and then to the **Description** tab page.
2. Choose `Task description` as the text type. The **Task description screen is displayed**.

   The **Task description** screen is displayed. You can create a text here using the SAP**script Editor**.
3. Enter a text that describes the task. You can use the following proposal:

   `<You can use this workflow to create a notification of absence.This will then be sent to your superior for review.You will be notified of the result of this review.`

   `If your request is rejected, you can revise it and resubmit it for review or withdraw it completely.>`
4. Choose to go back to the processing of the workflow.

**Determining agents**

To enable the workflow to be started in dialog, you have to assign possible agents to the workflow.

1. Choose in the application toolbar.

   The **workflow template: agent assignment** screen is displayed.
2. Position the cursor on the name of your workflow.
3. Choose **Properties…**.

   You go to the dialog box **Task**.
4. Set the **General Task** indicator.
5. Choose **Copy** and then.

   > **Caution**
   >
   > Designating your workflow as a general task means that every user in the system is authorized to start this workflow in dialog.
6. Exit the basic data of the workflow and choose **Save**.

## Result

You have created a workflow with its basic data. The required multistep task was created automatically by the system.

To create a workflow definition, you need tasks that are used as steps in the workflow definition.

**Additional information: Tasks**

A **task** can either be a single-step task or a multistep task. In our example of the notification of absence, making the application and checking the application are single-step tasks. The entire procedure involved in processing a leave request consists of these (and other) single steps, and is therefore a multistep task.

> **Note**
>
> In this tutorial, a single step task is generally described as a **task**. The difference between the task types is only explicitly explained if there is a risk of confusion over multistep tasks. The term **Workflow** is used as the umbrella term for the workflow template (and thus the multistep task) and the workflow definition. More precise differentiation only takes place if there is a risk of confusion.

For more information, see [Definition of Multistep Tasks](329-definition-of-a-multistep-task.md) in the **SAP Business Workflow** documentation.

On a technical level, the main difference between single-step tasks and multistep tasks is that:

- Every single-step task refers to an object method
- Every multistep task refers to a workflow definition

  A workflow definition is made up of a sequence of different steps (for example, all steps required to process a leave request).

**Standard tasks** and **workflow templates** are client-independent. **Customer** and **workflow tasks** are client-dependent. Customer and workflow tasks are no longer supported and are therefore no longer used in this tutorial.

An **Activity** is a possible step type in a workflow definition. An activity refers to a task. It references a task, which can be a single-step or multistep task (subworkflow).

For more information, see [Tasks and Task Groups](326-tasks-and-task-groups.md) in the **SAP Business Workflow** documentation.
