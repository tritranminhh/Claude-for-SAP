# Modeled Deadline Monitoring or Standard Escalation
Source: https://help.sap.com/docs/ABAP_PLATFORM_NEW/a602ff71a47c441bb3000504ec938fea/7517e5fa29924c01a0c4c4d5c61312cb.html?locale=en-US&version=202510.001

## Use

The runtime system enables deadline monitoring for work item execution. This deadline monitoring is not dependent on any application functions.

**Message recipient for missed deadline (standard escalation)**

If one of the deadlines set is missed, the relevant message
recipients for missed deadline are notified. All recipients receive a

missed deadline work item in the deadline message folder of their Business Workplace.

The notification text is displayed. You process it in the definition of the task in question. From the step definition you can go to the relevant task and
[process](195-maintaining-task-texts.md) the text on the tab page
**Description**.

> **Note**
>
> It is not possible to specify an individual text in the manner described for wait step deadline monitoring. You can implement an individual notification with modeled deadline monitoring (see below).

When you execute a missed deadline work item, information on the monitored and now late work item is displayed.

If a deadline is missed, the monitored work item does
**not** have the status
**completed**. The status and agent assignment of the monitored work item are not changed by the missed deadline and notification.

To implement the deadline monitoring as described, you maintain the
**reference date/time** and the data on the tab page
**Display text** in the step definition.

**Modeled deadline monitoring**

E-mail to recipients

If the notification of the recipients cannot or is not to be implemented as a work item, a missed deadline notification can also be sent as a mail or an external document.

1. Maintain the reference date/time and enter a name on the tab page
   **Modeled**. For more information, see
   [Maintenance of Deadline Tab Pages](205-deadline-tab-pages.md).
2. Model a step of the type
   [send mail](240-mail-transmission.md) in the newly created branch.

Keep in mind that the monitored work item does
**not** yet have the status
**completed**. The status and agent assignment of the monitored work item are not changed by the missed deadline and notification.

> **Note**
>
> In the case of deadline monitoring for wait steps, this is the only way of sending your own text to notify the recipients.

Missed deadline completes step

You can terminate the execution of the work item if a deadline is missed. This may be necessary if the activity to be executed no longer needs to be carried out or if it is to be dealt with by other agents. You must also insert a step of the type
**process control** in the new branch.

> **Note**
>
> You can use the Workflow Wizard model deadline monitoring to assist you in the creation of
> **modeled deadline monitoring**. Select the step that you want to monitor and choose the Workflow Wizard by double-clicking.

![diagram](images/278-modeled-deadline-monitoring-or-standard-escalation-img1.png)

You must make the following settings in the step definition of the step for which deadlines are monitored:

- Activate the outcome
  **processing obsolete**.
- Process the
  **reference date/time** on the relevant deadline tab page and enter a name on the tab page displayed there (
  **Modeled**).

Insert a final step of the type
**process control** in the new branch after the outcome
**deadline missed**. In its step definition, specify that the work item of the deadline-triggering step is to be set to obsolete. For more information, see
[Maintenance of Process Control](308-process-control.md).

In the branch
**processing terminated**, model the steps that are to be executed when the
**step termination due to missed deadline** is executed.

> **Note**
>
> A new branch is created in the workflow definition for each missed deadline type that you activate with a modeled response. Model all steps that are to be executed when this deadline type is missed in this branch. Model all steps that are to be executed regardless of the deadline type missed in the branch
> **processing terminated**.

The recipient for missed deadline is
**not** notified automatically. If a notification is to be sent, you must model this in the branch after the outcome
**deadline missed**. Use the
[send mail](240-mail-transmission.md) step type for this purpose.
