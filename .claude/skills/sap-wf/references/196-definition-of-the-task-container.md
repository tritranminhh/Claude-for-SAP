# Definition of the Task Container
Source: https://help.sap.com/docs/ABAP_PLATFORM_NEW/a602ff71a47c441bb3000504ec938fea/4f30bc7b847b18c7e10000000a42189e.html?locale=en-US&version=202510.001

## Use

This function is used to process the container elements of the
task container. Each task container already contains the

[workflow system elements](https://help.sap.com/docs/ABAP_PLATFORM_NEW/a602ff71a47c441bb3000504ec938fea/4f3def0b70421617e10000000a42189b.html?locale=en-US&version=202510.001) and any additional elements for the method parameters of the referenced object method.

You have to
[add additional elements](172-creating-container-elements.md) to the task container if:

- Additional values are required for variable replacement in the work item text, in the task description or in the other texts
- Additional information is required to resolve a default rule

Values are assigned to the task container at runtime in the following ways:

- By
  [initial value assignment](172-creating-container-elements.md)
- Using binding from the workflow, event, or method container.
