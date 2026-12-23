# Condition
Source: https://help.sap.com/docs/ABAP_PLATFORM_NEW/a602ff71a47c441bb3000504ec938fea/4f306cbc84f318c8e10000000a42189e.html?locale=en-US&version=202510.001

## Use

You use a
condition in a workflow definition in the following cases:

- If, at execution time, only one of two possible alternatives can be processed during the workflow, from a business point of view.
- If the workflow system can make a decision based on the contents of the workflow container without user interaction.

In the workflow definition, a condition is represented with the symbol
.

## Features

A condition is a branching in your workflow definition. The workflow system evaluates the condition by comparing elements of the workflow container with constants, system fields, or other fields. You define conditions in the condition editor, in which you can also define complex conditions.

The evaluation of a condition can return the results
**true** or
**false**.

## Activities

You maintain conditions on the screen
**Create step: Condition**. Here you must enter a step name, and
[define the conditions](180-condition-editor.md) and descriptions for the outcomes
**true** and
**false**. These names are used to label the two outcomes of the condition in the workflow definition.

> **Note**
>
> The currently valid condition is displayed on this screen. To change this or create a new condition, you must go to the condition editor by double-clicking.

**Result**

The system inserts a step of the type
**condition** into the workflow definition. The system adds a branch to the workflow definition for each outcome. To ensure the consistency of the block structure, all branches created are brought together before the next step of the workflow definition.
