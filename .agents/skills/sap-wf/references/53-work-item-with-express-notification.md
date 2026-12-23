# Work Item with Express Notification
Source: https://help.sap.com/docs/ABAP_PLATFORM_NEW/a602ff71a47c441bb3000504ec938fea/4f2c685c0428435ee10000000a421937.html?locale=en-US&version=202510.001

## Use

When the system creates a **work item** with **priority 1**, each of its recipients receives an express notification (dialog box with appropriate text) on the screen. The recipient can call the Business Workplace directly from the express message.

Excluded agents do not receive a message.

**Restrictions**

The system does not generate an express message in the following cases:

- if the user processes the work item immediately due to [advance with immediate dialog](471-advancing-with-immediate-dialog.md)
- if all users are recipients of the work item (this is the case with general tasks for which no responsible agents are defined)
- if the work item was forwarded

  The system only creates express notifications when a work item is created. An express notification is not created for the new recipients of **priority 1** work items that are forwarded.

If one of the recipients processes the work item, the other recipients still receive an express message.

## Features

Express messages are only sent for dialog steps as soon as the system has created them with the **ready** status. If the work item is created first with the **waiting** status because its requested start has not been reached yet, the express message is not sent until the status changes from **waiting** to **ready**.

## Activities

**How Is Priority Set?**

The priority of a work item can be determined for steps that require a dialog with the user. It is defined on the tab page **Miscellaneous** of the step definition.

The priority can also be changed by authorized users during execution. The corresponding setting options can be found in the work item display.
