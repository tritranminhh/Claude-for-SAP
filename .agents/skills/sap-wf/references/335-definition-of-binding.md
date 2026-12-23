# Definition of Binding
Source: https://help.sap.com/docs/ABAP_PLATFORM_NEW/a602ff71a47c441bb3000504ec938fea/4f3a11b260a818c9e10000000a42189e.html?locale=en-US&version=202510.001

## Use

At definition time you create binding definitions for the workflow. This involves specifying the [assignment rules](https://help.sap.com/docs/ABAP_PLATFORM_NEW/a602ff71a47c441bb3000504ec938fea/4f3df1a670421617e10000000a42189b.html?locale=en-US&version=202510.001) for how data is exchanged between two containers. At runtime these binding definitions are executed making workflow execution possible.

> **Note**
>
> If a target container from a source container element is to be filled with a binding at runtime and if the source container element is initial or unavailable, then determine in the options of the binding instruction whether the content of the target container element is changed by the binding.

You can also allocate values to container elements using initial value assignment at definition time.

> **Note**
>
> **Example**
> **Application**
> Within the transaction for creating an accounting document (object type `AccountingDocument`) is created, an event `created`) is created, which indicates that a document has been successfully created. This event is to be the triggering event of a workflow.
> **Incident**
> The **event container** is passed with this event.
> **Workflow container**
> **Binding to workflow**
> You define the following binding for this:

## Features

The graphic below illustrates which bindings can be defined.

![diagram](images/335-definition-of-binding-img1.png)

**Binding Definition from Task Container**

You define the bindings from the task container in the following two places:

In the definition of a task:

There are binding definitions to the:

- Method container (for import parameters of method)
- Rule container (for definition of default rules)

In the step definition in the Workflow Builder

The binding definition to the workflow container.

**Binding Definitions to Workflow Container**

You define the bindings from the workflow container within the Workflow Builder. There are binding definitions to the:

- Task container (activity, user decision, document from template, send mail, form step)
- Event container (event creator)
- Rule container (for definition of responsible agents and recipients)

**Binding Definition from Method Container**

You define the binding from the method container to the task container (for export parameters of the method with synchronous methods) during definition of a task.

**Binding Definition from the Rule Container**

You make the binding definition from the rule container to the workflow container during the definition of a step.

**Binding Definition from Event Container**

You define the bindings from the event container in the following three places:

- In the definition of a task for the binding definition to the task container (for triggering or terminating events of the task).
- In the Workflow Builder in the basic data of a workflow for the binding definition to the workflow container (for triggering events of the workflow).
- In the Workflow Builder in the definition of a wait step for the binding definition to the workflow container.

> **Note**
>
> The system makes proposals automatically for the binding definition between the workflow container and the task container. You can change these proposals. For information, see [Rule-Based Proposal for Binding Definitions](336-rule-based-proposal-for-binding-definitions.md).

## Activities

You define the bindings in the [binding editor](341-operation-of-the-binding-editor.md), which is always called via a definition tool. This cannot be done separately.
