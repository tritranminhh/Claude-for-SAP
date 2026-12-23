# Customize SAP Fiori Notifications for the Launchpad
Source: https://help.sap.com/docs/ABAP_PLATFORM_NEW/a602ff71a47c441bb3000504ec938fea/abe726f1e6ff4eea855c548d995547a5.html?locale=en-US&version=202510.001

To notify users about a task or a workflow step, use SAP Fiori notifications for `SAP Business Workflow`.

## Prerequisites

- You have created a flexible workflow. See [Create a Flexible Workflow](677-create-a-flexible-workflow.md "The business process specialists define approval workflows for a line of business or an organization.").
- For the configuration, you need the WF\_Admin authorization.
- You have activated your task provider.

## Context

To keep track of important events and to act on them immediately, configure sending and receiving notifications for mobile devices as
well as for the launchpad. To enable notifications, you activate the task provider to send the notifications for specific tasks or
workflow steps. Then, you configure your application to receive the notifications.

## Procedure

1. To configure your ABAP system, access the Implementation Guide by choosing **SAP Menu** → **Tools** → **Customizing** → **IMG** → **Execute Project**. Then, choose the **Display SAP Reference IMG** button. Alternatively, enter transaction code
   `SPRO`.
2. In the Implementation Guide, choose **ABAP Platform** → **Application Server** → **Business Management** → **SAP Business Workflow** → **Notifications** → **SAP Fiori Notifications** → **Configure Notifications**.
3. Switch to edit mode, and choose **Create New Entry**.
4. Select the task or the workflow step for which you want to create notifications.Use a task when all workflows that include this task should raise same notification. For a task, the
   **Version** and **Workflow Step** fields are not needed.

   > **Note**
   >
   > Standalone tasks cannot raise notifications. The task must be part of a workflow.

   For a workflow step, enter the definition **Version**, usually 0000. Only for major changes, for example, if
   a user decision has a new alternative, you can define an entry with a new original version to separate the configuration for
   old and new workflow instances. Create the new version with the **Copy** button. Enter a
   **Workflow Step**.

   To look up the **Task Number** and **Step**, start transaction SWDD\_SCENARIO and find
   your flexible workflow.
5. Set the **Active** flag.

   To disable notifications, remove the flag. We recommend that you deactivate all notifications before transport.
6. Optional. To group notifications for this task, set the **Groupable** flag.
7. Double-click the **No actions maintained** icon in the table row of your entry.
8. Configure the actions.

   You have the following options:

   - Enter the action text.
   - Enter the action text for mass execution if you have set the **Groupable** flag.
   - Hide actions on the notifications UI.
   - Enter the style of the actions buttons.

   Example:

   | Index | Action Text | Style |
   | --- | --- | --- |
   | 001 | Approve | Positive |
   | 002 | Reject | Negative |
9. Choose **Continue**.
10. Double-click the **No texts maintained** icon in the table row of your entry.
11. Enter the notification texts as needed.

    You have the following options:

    - Notification text without exposing sensitive information
    - Notification text including sensitive information
    - Text to display when notifications are grouped for mass execution

    Example:

    | Notification text without exposing sensitive information | Notification text including sensitive information |
    | --- | --- |
    | Approve or Reject the ORDER | Approve or Reject the ORDER &ORDER.PURCHASEORDER& |

    > **Note**
    >
    > To delete entries and no longer send notifications, choose **Remove Selected Entries**.
12. Choose **Continue**.
13. Choose **Save**.
14. Assign your changes to a transport request.
