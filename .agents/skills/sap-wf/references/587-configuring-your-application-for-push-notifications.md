# Configuring Your Application for Push Notifications
Source: https://help.sap.com/docs/ABAP_PLATFORM_NEW/a602ff71a47c441bb3000504ec938fea/5f15d6832748411ba43f41bd2d0053e9.html?locale=en-US&version=202510.001

Configure your application to enable push notifications in the SAP Fiori style for your
workflows in SAP Business Workflow.

## Prerequisites

- Your provider button in transaction `SWF_PUSH_NOTIF1` is green. For
  more information, see [Activating Your Task Provider for Push Notifications](586-activating-your-task-provider-for-push-notifications.md "Activate your task provider to enable push notifications in the SAP Fiori style for your workflows in SAP Business Workflow.").
- You have **WF\_Admin** authorization.

## Procedure

1. Call transaction `SWF_PUSH_NOTIF1`.
2. Change to edit mode.
3. Choose **Create New Entry**.
4. Choose a task within a workflow or the workflow step that you want to create notifications
   for.
   1. For a task within a workflow, you do not need to maintain **Version** and **Step**.
   2. For a workflow step, you have to maintain
      **Version** with the definition version, and you
      have to maintain **Step**.

      > **Note**
      >
      > The definition version is usually `0000`. For major changes only
      > (for example, there is a new alternative for a user decision), you
      > can define an entry with a new original version to separate the
      > configuration for the old and new workflow instances. You can create
      > the new version with the **Copy** button.
5. The text for **Object Name** is entered automatically.
6. Set the **Active** flag.

   > **Note**
   >
   > To disable notifications, remove the flag.

   > **Note**
   >
   > **Recommendation**
   > We recommend that you disable all notifications before
   > transporting.
7. Optional: You can group tasks to be executed at the same time, and send just one push
   notification for the group. If you want the notifications for a task to be
   grouped on the notifications UI, set the **Groupable**
   flag.
8. Choose **Actions**.
   1. Enter an **Action Text**.
   2. If you have set the **Groupable** flag, enter an **Action
      Text for Mass Execution**.
   3. Optional: By default, actions can be executed directly from push notifications. If you
      want to prevent them from being executable, select the
      **Hidden** checkbox.
   4. You can configure the style of the button for the actions.
9. Choose **Texts**.
   1. Configure a notification text without exposing sensitive information.
   2. Configure a notification text including sensitive information.
   3. Configure a text to display when notifications are grouped for mass execution.
10. To delete existing entries and therefore no longer send notifications, choose
    **Remove Selected Entries**.
11. Choose **Save**.

## Next Steps

To make the changes you have made to your workflow visible in your SAP Fiori launchpad, you
must refresh the cache in transaction
`/IWNGW/H_CLEAR_CACHE`.
