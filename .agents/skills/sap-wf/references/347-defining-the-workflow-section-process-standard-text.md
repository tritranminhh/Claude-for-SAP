# Defining the Workflow (Section) "Process Standard Text"
Source: https://help.sap.com/docs/ABAP_PLATFORM_NEW/a602ff71a47c441bb3000504ec938fea/4f3dfd8870421617e10000000a42189b.html?locale=en-US&version=202510.001

## Prerequisites

The single-step task is defined, with which the method `Create` (object type `STD_TEXT`) is created. For a description of the procedure, see [Defining the Standard Task "Create SAPscript Text"](345-defining-the-standard-task-create-sapscript-text.md).

The single-step task is defined, with which the method `ReplaceAndDisplay` (object type `STD_TEXT`) is executed. For a description of the procedure, see [Defining the Standard Task "Display SAPscript Text"](346-defining-the-standard-task-display-sapscript-text.md).

## Procedure

Add the following activities to the workflow definition. The two activities do not need to be consecutive.

**Activity for creating a text**

1. Define an activity in which you enter the single-step task for the method `Create` (object type `STD_TEXT`).

   This displays the dialog box **Define container elements and binding**, on which proposals for a binding and for new container elements of the workflow container are displayed.
2. Choose.

   The system creates the container element `STANDARDTEXT` in the workflow container, in which the object reference of the SAP**script** text created is stored. A binding is defined from the container element `_WI_Object_ID` in the task container to the container element `STANDARDTEXT` in the workflow container for this.

**Activity for displaying a text**

1. Define an activity in which you enter the single-step task for the method `ReplaceAndDisplay` (object type `STD_TEXT`).

   This displays the dialog box **Define container elements and binding**, on which proposals for a binding and for new container elements of the workflow container are displayed.
2. Choose.

   The single-step task requires the object reference of the SAP**script** text to be displayed.

   The system defines a binding from the container element `STANDARDTEXT` in the workflow container to the element `_WI_Object_Id` in the task container.
