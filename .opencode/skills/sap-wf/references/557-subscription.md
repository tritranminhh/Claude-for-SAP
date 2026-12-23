# Subscription
Source: https://help.sap.com/docs/ABAP_PLATFORM_NEW/a602ff71a47c441bb3000504ec938fea/4f3cf4dd944e2b93e10000000a42189e.html?locale=en-US&version=202510.001

## Use

In a subscription you define who receives messages for work items belonging to a particular category and when, as well as how these messages are structured.

You must create at least one subscription for each delivery schedule that is to be executed. Furthermore, you can also create subscriptions for individual users or different levels of granularity (see also:
[Granularity of Messages](565-granularity-of-messages.md)). For example, you can define a different delivery type for particular users.

## Activities

**Defining Subscription Basic Data**

1. In the toolbar, choose
   **New Entries** and enter an arbitrary name for the subscription.
2. Select the required
   [delivery schedule](560-delivery-schedule.md).

   To ensure that the delivery schedule is executed, you must schedule report
   **SWN\_SELSEN**, which executes the delivery, correspondingly (see also:
   [Report for Selection and Delivery](581-report-for-selecting-and-delivering.md)).
3. Select the required
   [delivery type](563-delivery-type.md).
4. Under
   **Granularity**, define whether notifications are delivered individually or grouped together as collective messages (see also:
   [Granularity of Messages](565-granularity-of-messages.md)).
5. In the
   **Receiver Type** field, choose the entry
   **Internal SAP User**.

   This applies for all subscriptions that belong to the
   **Workflow** scenario.
6. Enter the following in the
   **Recipient** field:

   - `<recipient>` for a particular user. This is always an SAP name in the WORKFLOW scenario.
   - \* (placeholder) for all recipients.

   To determine the e-mail address of the specified recipient, the following sources are checked in the specified order by default:

   - Central User Administration
   - Address that is specified in
     **SAPoffice** as the address for automatic forwarding
   - HR user management (including organizational management)

   You can change the sequence in the
   **General Settings view** (see also:
   [General Settings](561-general-settings.md)).

**Subscription Settings**

You can make the following settings in the
**Subscription Settings** view:

- Reminder function for unprocessed work items
- Front-end application that is started for displaying or executing the work items
- Front-end application that is started for displaying the SAP Workflow inbox

The following table shows the relevant parameters:

|  |  |
| --- | --- |
| **Parameters** | **Description** |
| REMINDER\_DAYS | Defines the number of days after which notifications for unprocessed work items are resent |
| SHOW\_ACTION\_DECISION\_AS | Defines whether a link is created for each decision alternative for user decisions. |
| SHOW\_ACTION\_DISPLAY\_AS | Defines the front-end application for displaying work items |
| SHOW\_ACTION\_EXECUTE\_AS | Defines the front-end application for executing work items |
| SHOW\_INBOX\_AS | Defines the front-end application for displaying the SAP Workflow inbox |

The following values are possible for the parameters for displaying or executing work items and for displaying the SAP Workflow inbox:

|  |  |  |
| --- | --- | --- |
| **Value** | **Description** | **More Information** |
| (blank) | Do not display | User must log on to the relevant system, open their Workflow inbox and execute the relevant action. |
| LINK1 | http link that starts the SAP GUI for HTML | You must specify the parameter WG\_HOST in the **General Settings** view. |
| LINK2 | http link that starts the SAP GUI for Windows | An SAP Shortcut is loaded and executed from an http link. This starts the SAP GUI for Windows. |
| ATTACH1 | Executable attachment that starts the SAP GUI for Windows | An SAP Shortcut is added to the message as an attachment. The SAP GUI for Windows is started when the user opens the attachment. |
| ATTACH2 | Currently not supported |  |

The following applies when starting the front end by means of an SAP Shortcut (value
**LINK2** and
**ATTACH1**):

If you use Single Sign-On and in the
**General Settings** view have entered a cross-company unique ID for the parameter
**SAPLOGON\_ID**, the user does not to log on to the system separately. Otherwise, the user must log on to the relevant system if they are not already logged on. If they are already logged on, the system opens a new session. Otherwise, the usual rules for SAP Shortcuts apply.

**Deactivating Subscriptions**

If you are currently not using a particular subscription, you can deactivate it. To do so, set the indicator
**Deactivated** in the
**Subscription Basic Data** view. You can reactivate the subscription again at any point.
