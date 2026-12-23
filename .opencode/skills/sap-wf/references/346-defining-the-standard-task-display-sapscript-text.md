# Defining the Standard Task "Display SAPscript Text"
Source: https://help.sap.com/docs/ABAP_PLATFORM_NEW/a602ff71a47c441bb3000504ec938fea/4f3dfb2a70421617e10000000a42189b.html?locale=en-US&version=202510.001

## Prerequisites

A SAP **script** text has been entered and the object reference is known in the workflow.

## Procedure

1. Choose **Tools** → **Business Workflow** → **Development** → **Tasks/Task Groups** → **Create**.
2. Select `Standard task` in the list field **Task** and then.
3. Enter the following data:

   - **Abbreviation**: Any abbreviation from your namespace
   - **Name**: Any task description
   - **Work item text**: Any text to identify the work item in the Business Workplace
   - **Object Type**: `STD_TEXT`
   - **Method**: `REPLACEANDDISPLAY`
4. Choose.

**Agent Assignment**

1. Choose **Additional Data** → **Agent Assignment** → **Maintain** to specify the possible agents for this single-step task.
2. Choose.

## Result

You have defined a single-step task that enables a SAP**script** text to be displayed when it is executed. The text to be displayed must be an object reference to an object of the type `STD_TEXT` in the container element `_WI_Object_ID` of the task container.
