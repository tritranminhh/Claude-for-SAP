# Rule-Based Proposal for Binding Definitions
Source: https://help.sap.com/docs/ABAP_PLATFORM_NEW/a602ff71a47c441bb3000504ec938fea/4f3a150860a818c9e10000000a42189e.html?locale=en-US&version=202510.001

## Use

The workflow system automatically makes proposals for the following binding definitions:

- Binding definition from workflow container to task container
- Binding definition from task container to workflow container
- Binding definition from task container to method container
- Binding definition from method container to task container

Upon request, you can have a proposal made for all bindings of the Web activity.

If additional elements are required in a container for this proposal, the system offers to create these elements.

## Features

The system evaluates the
data type references of the relevant container elements and follows specific rules to generate a proposal for the binding definition.

> **Note**
>
> When determining possible binding rows, only the first level of the container element is ever evaluated. If, for example, you want to define a binding from an object type attribute to a container element, you must always perform this manually.

If the system
**cannot** establish a valid binding definition with the elements available, it proposes an appropriate new element for the workflow container and a binding definition based on this new element.

If the system can establish
**more than one** valid binding definition with equal probability using the elements available, it does not propose any binding definition.

The system displays the proposals for new elements in the container in the upper part of the screen and the proposals for the binding definitions in the lower part of the screen.

**Rules for Binding Generation**

For each binding definition proposal, you can display the rules used by the system to establish the proposal. To do this, double-click
or
of the binding definition.

**Additional Information**

If the system does
**not make any** proposals for the binding definition to the target container for a particular element, you can display the reasons behind this.

To do this, choose
**Further information**. A dialog window with a list of the affected elements is then displayed. Select an element and choose
for more information.

## Activities

You can adopt the proposed container elements and binding definitions without changing them.

If you do not want to adopt a proposal for a new element or a binding definition, you proceed as follows:

1. You deselect the proposal that you do not want to adopt.
2. Choose
. If applicable, the binding definition that uses a deselected container element is then also deselected.
3. To adopt a proposal after changes, you select
.

If you want the system to create a new element in the container for this binding, even though a proposal has been made for the binding using an existing element, you proceed as follows:

1. You position the cursor on the line with a proposed binding.
2. Choose
. The system then proposes a new element for the container, which has the same name as the element in the source container.

   The system enters this proposal in the upper part of the screen. The proposal for the binding refers to the new element.
3. To adopt the proposal after changes, you choose
. You can also make more changes as described above.
