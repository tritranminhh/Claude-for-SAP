# Processing SAPscript Texts as a Step in the Workflow
Source: https://help.sap.com/docs/ABAP_PLATFORM_NEW/a602ff71a47c441bb3000504ec938fea/4f3df7ac70421617e10000000a42189b.html?locale=en-US&version=202510.001

## Use

**SAPscript standard texts** can be entered and displayed at runtime as part of a workflow.

## Integration

The object type `STD_TEXT` (**SAPscript standard text**) is defined in the **Business Object Repository** with methods for creating, editing, and printing.

## Activities

If you want to enter a text as a step in a workflow **at runtime** and this text is to be read by another employee in one of the subsequent steps, the following activities are required:

1. Define a single-step task for entering a text. The user who executes the work item in question at runtime has to enter a text. For more information, see [Defining the Standard Task "Create SAPscript Text"](345-defining-the-standard-task-create-sapscript-text.md).
2. Define a single-step task for displaying the text. For more information, see [Defining the Standard Task "Display SAPscript Text"](346-defining-the-standard-task-display-sapscript-text.md).
3. Include both steps into a workflow definition. For more information, see [Defining the Workflow (Section) "Process SAPscript Text"](347-defining-the-workflow-section-process-standard-text.md).

**Procedure at runtime**

At runtime the recipient of the work item enters a SAP**script** text in the first step. Text variables can be used to reference values from the task container of this single-step task. Knowledge of the task container is required to use this variable replacement option.

This text is displayed to the user who executes the work item in the second step.

**Printing standard texts**

The following methods of the object type `STD_TEXT` enable users to print the standard texts, and can be used in single-step tasks:

- `ReplaceAndPrintBatch` (**Print text with symbol replacement in background**)

  The printer and print attributes must be passed as parameters.
- `ReplaceAndPrint` (**Replace text symbols and print text**)
