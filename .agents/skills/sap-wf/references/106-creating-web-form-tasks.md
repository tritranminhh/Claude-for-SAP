# Creating Web Form Tasks
Source: https://help.sap.com/docs/ABAP_PLATFORM_NEW/a602ff71a47c441bb3000504ec938fea/4f14fa39c64f411be10000000a42189d.html?locale=en-US&version=202510.001

## Prerequisites

You need a
Web Form Task to insert an activity in a workflow that can be executed in the Web Workplace.

> **Note**
>
>

The following parts of the task definition characterize a Web form task:

- Extending the container definition to include the elements that are to be processed as fields on your form.
- Use of the object method
  `HTMLProcess` of the object type
  `FORM`.

## Procedure

**Define Web Form Tasks**

1. Choose
   **Tools** → **Business Workflow** → **Development** → **Definition Tools** → **Tasks/Task Groups** → **Create**.
2. Choose the type
   `TS` for standard task in the
   **Task type** field.
3. Choose
.

   > **Note**
   >
   > Alternatively, you can also create a new task from the Workflow Builder. Create a step of the activity type and go to the Control tab page. Here choose
   > **Create Task**.
4. Define the basic data of your task.
5. Enter
   `FORM` as the object type and
   `HTMLProcess` as the object method.

**Extend the container definition**

All of the data that is to be displayed to the form user or changed must exist as container elements in the task container.

1. Choose
   to call the container editor.
2. The container already contains the standard
   [system elements](https://help.sap.com/docs/ABAP_PLATFORM_NEW/a602ff71a47c441bb3000504ec938fea/4f3def0b70421617e10000000a42189b.html?locale=en-US&version=202510.001). To add elements to the container, choose
.

   You can only transfer and display single values (not object references) using a Web form. If you want to add container elements for this purpose, therefore, you must always create them with a data type reference to a table field in the ABAP Dictionary.
3. Set the following indicators for every container element that is to be used on the web form:

   - If the contents are to be displayed on the form, set the
     **Import** indicator.
   - If the contents are to be entered for the first time on the form, set the
     **Export** indicator.
   - If the contents are to be displayed and changed on the form, set both the
     **Import** and
     **Export** indicators.

     > **Note**
     >
     > If you change a container element that is used on a web form, you have to generate the
     > **Web transaction** again.

**Further Procedure**

Complete the task definition:

1. Declare the
   Possible Agents of the task.
2. Save the task definition.
