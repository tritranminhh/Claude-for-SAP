# Defining a Workflow/Task to Be Started with Webforms
Source: https://help.sap.com/docs/ABAP_PLATFORM_NEW/a602ff71a47c441bb3000504ec938fea/4f14fb04c64f411be10000000a42189d.html?locale=en-US&version=202510.001

## Prerequisites

You are familiar with the procedure for
[Defining a Task](189-definition-of-task.md) or
[Defining a Workflow](189-definition-of-task.md).

## Procedure

You want to define the task or the workflow that is to be started by the
**Web form**.

> **Note**
>
> In addition to the standard definition, you must also expand the container definition with the elements that are entered from your form, and that are to be processed in the workflow.

1. To create a workflow,
   [Start the Workflow Builder](148-calling-the-workflow-builder.md). To create a task that is to be started as a single step task,
   [Create a Standard Task](327-creating-and-maintaining-tasks.md) and define the basic data.
2. Save the workflow or the task in the package that you have also used for the
   **Namespace Maintenance**.

**Extend the container definition**

Now extend the container to include the elements that are to be filled using the form.

1. If you create a task, choose
   to call the container editor. If you create a workflow, open
   **Workflow Container**.

   The container already contains system elements of the
   [Workflow](https://help.sap.com/docs/ABAP_PLATFORM_NEW/a602ff71a47c441bb3000504ec938fea/4f3df01070421617e10000000a42189b.html?locale=en-US&version=202510.001) or of the
   [Task Container](https://help.sap.com/docs/ABAP_PLATFORM_NEW/a602ff71a47c441bb3000504ec938fea/4f3def0b70421617e10000000a42189b.html?locale=en-US&version=202510.001) as standard.
2. Create a suitable container element for all of the fields you want to fill in the form. Define these elements as import elements. For more information, see
   [Creating Container Element](172-creating-container-elements.md).

   You can only transfer single values (not object references) from the form. If you want to add container elements for this purpose, therefore, you must always create them as single-line elements with a data type reference to a table field in the ABAP Dictionary.

   When generating the HTML template the container element
   **name** is also used as the name of the input field.

   > **Note**
   >
   > Note that when later changes are made to the name of container elements, the
   > **Web transaction** must be regenerated.
3. Complete the workflow definition or task definition.
