# Block Orientation in the Workflow Definition
Source: https://help.sap.com/docs/ABAP_PLATFORM_NEW/a602ff71a47c441bb3000504ec938fea/4f306f4884f318c8e10000000a42189e.html?locale=en-US&version=202510.001

## Use

A **technical lock** is the **elementary structural element** of a workflow definition.

A block **always** contains a consistent arrangement of steps and operators. A block has one start and one end.

When you define a workflow, you always nest blocks **in each other** or define blocks **after each other**. A block can never cover an existing block border.

When you create a new step or change an undefined step, a complete block is always generated. Functions such as **delete**, **cut**, or **paste** **always affect the whole block** too.

> **Note**
>
> **Example**
> When you create a **condition** step, a new block is generated.
> In addition to the actual step with the condition check, this block also contains the two results of the condition check in the form of outcomes with an undefined step in each of the two possible branches.
