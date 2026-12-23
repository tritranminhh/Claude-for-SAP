# Technical Implementation
Source: https://help.sap.com/docs/ABAP_PLATFORM_NEW/a602ff71a47c441bb3000504ec938fea/4f41e408dd89535fe10000000a421937.html?locale=en-US&version=202510.001

## Use

**Object types**

Object technology is used to implement the interface between the SAP functions and the workflow system.

The following information is of a technical nature. You require this information if you are interested in the details of implementation or want to make your own enhancements.

- [Object Type FORMABSENC](465-object-type-formabsenc.md)
- [Object Type SELFITEM](461-object-type-selfitem.md)

**Tasks**

The tasks used here are available as "modules" and can also be used in other workflow scenarios without any modifications.

- [SAP Task AF\_approve (Approve Notification of Absence)](629-task-af-approve-approve-notification-of-absence-demo.md)
- [SAP Task AF\_update (Revise Notification of Absence)](630-sap-task-af-update-revise-notification-of-absence-demo.md)
- [SAP Task AF\_delete (Delete Notification of Absence)](631-task-af-delete-delete-notification-of-absence.md)
- [SAP Task AF\_Txt\_Send (Send Long Text After Approval)](632-task-af-txt-send.md)

**Agent determination rules**

Rules for agent determination are normally defined very specifically for an application scenario.

One exception is the rule for determining an employee's superior. This rule is used in this example for processing a notification of absence in an extended form. For more information on the general use of this rule, see
[Rule Manager (Superior of...)](633-rule-manager-superior-of.md). The rule used in this example is, in addition to the determined superior, also delivered to the applicant, so that no errors are generated in the case of an incomplete organizational plan.

**Workflow**

The business process flow is implemented as a workflow. You can find this workflow in your SAP System.

- [SAP Workflow AF\_process (Process Notification of Absence)](634-workflow-af-process-process-notification-of-absence.md)
- [Details of the Workflow Definition](635-details-of-the-workflow-definition.md)
