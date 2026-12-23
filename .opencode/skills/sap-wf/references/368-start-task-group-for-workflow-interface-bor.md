# Start Task Group for Workflow Interface (BOR)
Source: https://help.sap.com/docs/ABAP_PLATFORM_NEW/a602ff71a47c441bb3000504ec938fea/4f3515e646455540e10000000a421937.html?locale=en-US&version=202510.001

## Use

The
**Start task group for workflow** interface contains the
`GetTaskGroup` method, which is used to restrict the selection of workflows that can be started in the Generic Object Services. You define the workflows that can potentially be started in a task group, and the task group is transferred to the method at implementation.

For more information, see
[Generic Object Services (BC-SRV-GBT)](https://help.sap.com/docs/ABAP_PLATFORM_NEW/a602ff71a47c441bb3000504ec938fea/4d078bd464e05dc6e10000000a42189c.html?locale=en-US&version=202510.001).

## Activities

Position the cursor on the entry with a blue background that has the component name
**Interfaces**, and choose
. Enter
`IFWFTSKGRP` in the input field.

In the program for implementing the object type, enter the task group containing the workflows that can be started using the corresponding objects.
