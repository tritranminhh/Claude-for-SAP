# Condition Editor
Source: https://help.sap.com/docs/ABAP_PLATFORM_NEW/a602ff71a47c441bb3000504ec938fea/4f306d9b84f318c8e10000000a42189e.html?locale=en-US&version=202510.001

## Use

The remaining process flow of a workflow depends on a condition at various points. The evaluation of a condition always returns either the result **true** or the result **false**. You use the condition editor to formulate a condition.

|  |  |
| --- | --- |
| **Using a condition** |  |
| Step types [Condition](288-condition.md), [Multiple Condition](291-multiple-condition.md) (switch only) | The result of the evaluation decides which of the modeled branches the workflow processes. |
| Step type [Loop (UNTIL)](311-until-loops.md) | The result of the evaluation decides whether the loop is processed again or not. |
| Step type [Fork](317-forks.md) | The result of the evaluation decides whether parallel processing is ended, even if the number of **necessary branches** is not yet reached. |
| Step types [Activity](185-activity.md), [Form](246-form-steps.md), [Document from Template](272-document-from-a-template.md), [Wait Step](297-wait-step.md), [Web Activiyt](227-web-activity.md), and [User Decision](256-user-decisions.md) on the tab page **Conditions**. | The result of the evaluation decides whether the work item is generated or if the work item is completed. In addition, you can enter a condition to check the result of the execution. |
| [Basic data](166-version-independent-basic-data-of-a-workflow.md) for a workflow | A start condition can be defined for a triggering event. The workflow is only started if this is fulfilled. |

## Features

There are two modes for working with the condition editor, which differ only in the display and the way you select expressions and operators. To change between these modes, select. The following modes are available for display:

**Direct text entry (traditional mode)**

You can select the expressions and operators for constructing the condition using the F4 input help.

**Mouse-oriented (PC mode)**

The screen of the condition editor is divided into the following areas:

![diagram](images/180-condition-editor-img1.png)

> **Note**
>
> The mouse-oriented mode requires a 32-bit platform.

**Processing**

The current condition is displayed and can be edited here. Every condition has the general form:

**[<Not>] <Expression> <Operator> <Expression> [<And/Or>**

**<Not> <Expression> <Operator> <Expression>...]**

**Expression**

Here you will find the following input options for expressions.

- System Fields
- Container elements of the workflow container

  You can also access the fields of a structure or the attributes of an object that a container references.

**Operators**

The operators available appear here. When an operator is chosen, it is inserted into the current line of the condition and replaces an operator that is already there.

|  |  |  |
| --- | --- | --- |
| **Operator** | **Meaning** | **Remarks** |
|  | equal to |  |
|  | not equal to |  |
|  | less than |  |
|  | Less than or equal to |  |
|  | greater than |  |
|  | Greater than or equal to |  |
|  | Matches pattern | c1 matches pattern c2  Ordinary characters and wildcard characters can be entered in pattern c2. "\*" denotes a character string and "+" denotes a character. |
|  | does not match pattern | c1 does not match c2  "c1 NP c2" is equivalent to "NOT (c1 CP c2)" |
| **CE** | Table contains element | c1 contains c2  The multiline element (multiline expression) c1 contains c2. |
| **NE** | Table does not contain element | c1 does not contain c2  The multiline element (multiline expression) c1 does not contain c2. |
| **EX** | Object/element exists | Element exists in container or referenced element exists – **expression2** is not required. |
| **NX** | Object/element does not exist | Element does not exist in container or referenced element does not exist – **expression2** is not required. |

|  |  |  |
| --- | --- | --- |
| **Operator** | **Meaning** | **Remarks** |
| AND | And |  |
| OR | Or |  |
| NOT | Not | The whole condition line is evaluated and the result negated. |

**NOT** is stronger than **AND**, and **AND** is stronger than **OR**.

> **Note**
>
> **Example**
> A condition of the form **A OR B AND C OR D** is equivalent to **A OR (B AND C) OR D**

Constants

You can enter a constant in this input field for **expression2**. The format of the constant entered depends on **expression1**.

Parentheses

You can structure the condition using parentheses and activate the display of the contents of the parentheses selectively.

## Activities

**Editing Conditions**

The description below applies to operation in mouse-oriented mode.

The expression you can enter or change is indicated by. To create or edit a condition, you first select the relevant expression field in the condition by double-clicking and then define the content.

Usually at least one of the two expressions refers to a container element of the workflow container.

If you choose an operator or a logical operator, it is transferred automatically to the line in which the selection is located. If you delete a condition line, the logical operators **AND** and **OR** of the previous line are also deleted. If you select a **NOT** operator that already exists in a line again, it is deleted.

**Using Parentheses and Comments**

To insert parentheses into an existing condition, you select the condition lines around which parentheses are to be inserted and choose.

You can change the comment for parentheses. Note that this text is not translated.

**Expanding or Collapsing Parentheses**

You can display or hide the contents of all or individual pairs of parentheses. The position of the cursor has the following effects:

- In the input field outside all parentheses: All parentheses are affected.
- Inside a pair of parentheses or on a line containing parentheses: One pair of parentheses is affected.

To hide the content of parentheses, you select and to display it.

**Syntax Check**

To check the condition for syntax errors, you select.

**Testing Conditions**

You can test your condition at definition time.

**Test Data**

You create the test data required as follows:

- Use real data from a work item container. To do this, choose **Retrieve test data from work item**.
- Enter the values directly. Select for this.

**Test**

Choose.

After the test you can use **Test analysis** to see how the test result arose, and **Display test messages** to display the test messages again.
