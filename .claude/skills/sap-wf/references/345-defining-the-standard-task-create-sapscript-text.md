# Defining the Standard Task "Create SAPscript Text"
Source: https://help.sap.com/docs/ABAP_PLATFORM_NEW/a602ff71a47c441bb3000504ec938fea/4f3dfbef70421617e10000000a42189b.html?locale=en-US&version=202510.001

## Procedure

1. Choose **Tools** → **Business Workflow** → **Development** → **Tasks/Task Groups** → **Create**.
2. Select `Standard task` in the list field **Task** and then.
3. Enter the following data:

   - **Abbreviation**: Any abbreviation from your namespace
   - **Name**: Any task description
   - **Work item text**: Any text to identify the work item in the Business Workplace
   - **Object Type**: `STD_TEXT`
   - **Method**: `CREATE`
4. Choose.

**Agent Assignment**

1. Choose **Additional Data** → **Agent Assignment** → **Maintain** to specify the possible agents for this single-step task.
2. Choose.

## Result

You have defined a single-step task that enables a SAP **script** text to be created when it is executed.

This creates an object of the type `STD_TEXT` (**SAPscript standard text**). The reference to this object is stored in the container element `_WI_Object_ID` of the task container after execution of the method.

If you use this task as an activity in a workflow definition, you must pass this reference in the binding from the task container to the workflow container. To do this you require a container element in the workflow container with a data type reference to the object type `STD_TEXT`.

> **Note**
>
> This text is displayed in another single-step task **Display Standard Text**. Therefore this single-step task should really only be used as a step in a workflow definition.
