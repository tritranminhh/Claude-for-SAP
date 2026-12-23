# Unit 6: Task: Define "Check Notification of Absence”
Source: https://help.sap.com/docs/ABAP_PLATFORM_NEW/a602ff71a47c441bb3000504ec938fea/4f30554c83c51617e10000000a42189b.html?locale=en-US&version=202510.001

## Use

You define the task **Check notification of absence**. This task is incorporated into your workflow definition as the second step.

As this is not the first task you have defined, many steps will doubtless be familiar to you. (Refer to [Unit 4/5: Defining Task "Create Notification of Absence” and Integrate Activity Step Type](127-unit-4-5-defining-task-create-notification-of-absence-and-in.md).)

## Prerequisites

The object type used (here: **FORMABSENC** (notification of absence)) and the required method (here: **Approve** are already defined and implemented in **Business Object Repository**.

## Procedure

This time, you will not define the task directly from the Workflow Builder, but independently in task maintenance.

1. Choose **Tools** → **Business Workflow** → **Development** → **Definition Tools** → **Tasks/Task Groups** → **Create**.

   The **Task: Maintain** screen appears.
2. In the **Task type** field, choose the `Standardaufgabe` entry.
3. Choose.

   The **Standard task: Create** screen and are on the **Basic Data** tab page.

**Entering the basic data**

1. Enter an **abbreviation** (of your choice) and a **name** (of your choice) for the task to be created.

   - **Abbreviation**: < **ini**`_check`>
   - **Name**: < `Check notification of absence (`**ini**`)`>
2. **Object type and method**

   Enter an **object type** and a **method**:

   - **Object Category**: `BOR object type`
   - **Object Type**: `FORMABSENC`
   - **Method**: `APPROVE`

   You can also use the F4 input help to select the method.
3. **Work item text**

   In the **Work item text** field, enter the text `Check notification of absence from`.
4. Choose. Save your task as a local object.
5. You can include variables in your work item text to be filled with values from the task container at runtime.

   The name of the creator of the notification of absence is to be included into the work item text. As soon as the work item appears in the superior’s Business Workplace, the name of the creator appears in the work item information text.

   Position the cursor in the work item text after the word `of`.
6. Choose.

   The **Choose an expression** dialog box is then displayed.
7. Choose the expression Notif. of absence by double-clicking the **Container** node. **Notif. of Absence** → **Issuer object ref.** → **Name**.

   > **Note**
   >
   > If **\_WI\_Object\_ID** is displayed instead of **Notif. of absence** choose. The system then displays the description of the expressions instead of their technical names.

   The variable `&\_WI\_Object\_ID.Creator.Name&` has been added to the work item text automatically. The variable name displayed here is the technical name of the expression.

You can integrate all of the elements in the task container in your work item text. This enables you to include information into the work item text, which is not available until runtime.

**Entering the description text**

1. Go to the **Description** tab.

   Choose `Task description` in the **Text type** field.
2. The current task description is then displayed. This text is intended to inform future recipients of a work item in which this task is referenced and help them in their work.

   The text will often be similar to the work item text or may supplement it.
3. Choose.
4. Enter the following text:

   `Check notification of absence no.``&\_WI\_OBJECT\_ID.NUMBER&` `from` `&\_WI\_OBJECT\_ID.CREATEDATE&` `of employee` `&\_WI\_OBJECT\_ID.CREATOR.NAME&.`.

   `Decide whether to approve the request.`

   If you want to insert an expression from the task container as a text variable, you have to choose **Include** → **Expression**. Then choose the relevant expression in the **Choose an expression** dialog box by double-clicking the **Container** node. You **cannot** insert an expression manually in the text.
5. Choose.
6. Choose.

**Determining possible agents**

1. Choose **Additional Data** → **Processor Assignment** → **Maintain**.

   The **Standard task: Maintain agent assignment**.
2. Position the cursor on the name of your task.
3. Choose.

   You go to the **Choose agent type** dialog box.
4. Double-click **Job**.

   The **Choose Job** dialog box is displayed.
5. Enter either part of or the full abbreviation of the job that you created for the head of department in [Unit 1: Define Organizational Structure](124-unit-1-define-organizational-structure.md) and select the required job.

   You return to the **Standard Task:**.**Maintain agent assignment** screen.
6. Choose.

   You have linked the task to the job of a head of department. In the organizational plan, you use this job to describe a position. The holder of the position is also displayed.
7. Choose.
8. Choose.

## Result

The task for checking the notification of absence is defined in full. You can now exit the screen for defining a task.

In the next unit, you will incorporate this task into your workflow.

> **Note**
>
> Display your organizational plan again.
> 1. Choose **Tools** → **Business Workflow** → **Development** → **Definition Tools** → **Organizational Management** → **Organizational Plan** → **Display**.
> 2. Choose your organizational unit in the search area. Display it by double-clicking the entry in the table.
> 3. In the overview screen, choose the arrow on the right next to and then **Staff assignments (list)**.
> 4. Display a detailed view of the position of the head of department by double-clicking the entry in the list.
> Here, you can see that this position is assigned to the job and, on the **Tasks** tab, that it is also assigned to the task **Check notification of absence**.
