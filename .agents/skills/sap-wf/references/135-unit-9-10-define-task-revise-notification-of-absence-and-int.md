# Unit 9/10: Define Task "Revise Notification of Absence” and Integrate Activity Step Type
Source: https://help.sap.com/docs/ABAP_PLATFORM_NEW/a602ff71a47c441bb3000504ec938fea/4f30168983c51617e10000000a42189b.html?locale=en-US&version=202510.001

## Use

You will now add the activity **Revise notification of absence** to your workflow definition. You will create the required task within the workflow definition.

## Procedure

Start the Workflow Builder and open your workflow definition in change mode. Proceed as described in [Unit 7: Integrate Activity Step Type](131-unit-7-integrate-activity-step-type.md).

**Creating an activity as a step in the workflow definition**

1. Choose under step type. The cursor changes shape.
2. Position the cursor on the **Undefined** step that follows the outcome **Revise** after the user decision, and click.

   By doing so, you add an **activity** to your workflow definition. The step definition is shown in the right-hand part of the screen. You are on the tab page **Control**.

**Creating a standard task for use in this step**

1. Choose the arrow on the right next to the and then **Create Task**.

   The **Basic data** tab in the **Standard task: Create** screen is then displayed.
2. Enter the following data:

   - **Abbreviation**: < **ini**`revis`>
   - **Name**: < `Revise notification of absence (`**ini**`)`>
   - **Work item text**: < `Revise notification of absence`>
   - **Object Category**: `BOR object type`
   - **Object Type**: `FORMABSENC`
   - **Method**: `UPDATE`

   You can also use the F4 input help to select the method.
3. Save your task as a local object and exit the task definition.

   You then return to the step definition in the Workflow Builder. For this task, a binding must be defined between the workflow and task containers. The system proposes a binding and displays it for you to check in the **Define container elements and binding** dialog box. This proposal defines that the object reference to the notification of absence is transported **from** the workflow container (container element `AbsenceForm`) **to** the task container (container element `\_WI\_Object\_ID`).
4. Confirm the proposal with.

   The system has entered the abbreviation for the new task in the **Task** field. The **Step description** field contains a description of the task. You can change this entry if necessary.
5. Choose.
6. Position the cursor on the name of your task.
7. Choose **Properties…**.
8. Set the **General Task** indicator.
9. Choose **Copy** and then.

   The screen for editing the standard task is then displayed.
10. Choose **Workflow initiator (expression)** under **Agents**.

    The system enters the expression `&\_WF\_INITIATOR&` as the responsible agent in the **Expression** field and in the input field beside the checkbox.
11. Switch to the **Outcomes** tab and enter a description (for example, `request revised`) for the **Step executed** outcome.

**Concluding the step definition**

1. Choose to check the step definition.
2. Choose to exit the step definition.
3. Choose to view the entire workflow definition in the workflow area on the screen.

   You will notice that your workflow definition now contains a new step (the activity just created). The undefined step is also still there.
4. Choose.

   The workflow definition is checked, saved, and, provided it does not contain any errors, activated. The system displays a message if problems are encountered during the test.

## Result

You can now subject your workflow definition to another test. Carry out the test as described in [Third Test](134-third-test.md).

**Test proposal**

To test the new step, proceed in the following order:

1. Create notification of absence.
2. Reject notification of absence.
3. User Decision: Revise.
4. **Revise request** (the new step)

> **Note**
>
> Since you are both the requester and approver and because **advancing with immediate dialog** is activated, all of the steps are presented to you directly.
