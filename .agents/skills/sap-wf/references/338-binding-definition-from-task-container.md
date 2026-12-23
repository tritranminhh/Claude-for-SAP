# Binding Definition from Task Container
Source: https://help.sap.com/docs/ABAP_PLATFORM_NEW/a602ff71a47c441bb3000504ec938fea/4f3c056cb4d51a5be10000000a42189e.html?locale=en-US&version=202510.001

## Use

You can define bindings from the task container to the following containers:

- Workflow container
- Rule container
- Method container

## Features

**Binding definition to workflow container**

The binding is applied after execution of the work item. The binding can be defined in step type definitions that refer to a task. It is necessary if you require information for the workflow, which is available **after** execution of the underlying object method.

Special information on object reference

If an object is created (for example, with the method `Create`) or established (for example, with the method `Find`) in task processing, **you must define** the binding from the element `_WI_Object_ID` in the task container to the element in the workflow container, which can contain the object reference. The information is only available in the workflow, and therefore for the subsequent steps, if you have defined this binding.

> **Note**
>
> If the workflow container **contains an element** which is defined with a data type reference to the same object type that is created in the referenced task, this binding definition is proposed automatically when an activity is defined.
> If **no element** with an appropriate data type reference **is available** in the workflow container, a suitable element is added to the workflow container and the binding entered.

Actual agent: Element \_WI\_Actual\_Agent of the task container

If you want to transfer the actual agent of a work item (available under the element ID `_WI_Actual_Agent` in the task container) to the workflow container for further use, you define an appropriate element in the workflow container to contain this information.

You create this element with a reference to the ABAP Dictionary field `WFSYST-AGENT`.

> **Note**
>
> The binding from the step container back to the workflow container is only executed once a method has been successfully executed. The binding is **not** executed in the following situations:
> - Editing of the work item is refused (for example, from the Business Workplace)
> - An administrator or a control step sets the work item to obsolete
> - A deadline is activated and steps in a modeled outbound channel are executed
> - The 'cancel work item' condition for the step is true, and the step is canceled immediately without executing the method
> To nevertheless be able to determine the actual agent in the cases above, use the container element \_PREDECESSOR\_WI in order to access the previous work item. The expression &\_PREDECESSOR\_WI.WORKITEMID& gets the work item ID of the previous work item, for example.
> For detailed information about using the container element \_PREDECESSOR\_WI, see SAP Note 903692.

Result of the object method: Element \_WI\_Result of task container

The result of the object method is available under the element ID **result** (`_WI_Result`) in the task container. You must define an appropriate element in the workflow container, if you want to transfer the result into the workflow container. When defining the container element, use the same data type reference that the element `_WI_Result` has in the task container.

> **Note**
>
> **Example**
> You require the result of this activity in a subsequent step of the type **loop (UNTIL)** in order to formulate the loop condition.

**Binding definition to rule container**

You define this binding in the definition of a task if you have entered rules for one or more recipient types on the tab page **Default rules**.

You must add the elements required to resolve the rule to the task container in order to define a binding between these new elements and the appropriate elements of the rule container.

> **Note**
>
> Note that you must create a binding from the workflow container to the task container in the step definition, via which these "new" container elements are given their values.

Depending on the type of the rule for agent determination, you need to transfer the following data:

| Rule type | What is transferred in the binding? |
| --- | --- |
| Responsibilities | Responsibilities Container elements that are used for the responsibility check |
| Organizational Data | Attribute of the business object that refers to the organizational object |
| Function Module | Container elements that are used as import parameters for the function module |

**Binding definition to method container**

The task container is completely copied to the method container at runtime as standard.

You can define this binding definition when defining a task. SAP only recommends that you do this if you do **not** explicitly want to provide the import parameter of the method with data or if you define your own binding from the method to the task container.

> **Caution**
>
> If you define the binding of the task to the method container, you also have to define the binding from the method to the task container. The content of the container is only automatically copied to the relevant target container if you do not define either of the two bindings.

Catering for the container elements \_WI\_Object\_ID

The container element `_WI_Object_ID` in the task container is not incorporated into the binding definition to the method container. At runtime, the workflow system ensures that the object reference from the element `_WI_Object_ID` is available in the key fields in the program of the object type.

## Activities

For more information, see [Operation of the Binding Editor](341-operation-of-the-binding-editor.md).
