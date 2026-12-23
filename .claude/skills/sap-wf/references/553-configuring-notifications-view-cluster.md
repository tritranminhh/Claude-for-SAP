# Configuring Notifications (View Cluster)
Source: https://help.sap.com/docs/ABAP_PLATFORM_NEW/a602ff71a47c441bb3000504ec938fea/4f3b00805cc018c8e10000000a42189e.html?locale=en-US&version=202510.001

## Use

To use and administer the extended notifications for SAP Business Workflow, you usually use the browser-based administration application (see also:
[Notification Administration (Browser)](547-notification-administration-browser.md)).

Alternatively, you can administer and configure the extended notifications by using a view cluster. You can make further configuration settings by using the view cluster, for example, to change the sequence for determining the addresses of recipients. You also require the view cluster if you want to develop your own extensions.

For more information about working with view clusters, see:
[Creating a View Cluster](https://help.sap.com/docs/ABAP_PLATFORM_NEW/a602ff71a47c441bb3000504ec938fea/4dc15666578c1c36e10000000a42189b.html?locale=en-US&version=202510.001).

The view cluster for configuring notifications can only be opened in write-to mode by
**one** user at a time.

Prerequisites

- You are able to send e-mails or SMS (by using SAPconnect or Business Communications Services, for example).
- You must have the relevant transport authorization for transaction
  **SWNCONFIG**.
- You have activated the following services in transaction SICF (HTTP Service Hierarchy Maintenance).

  - Service for creating message contents:

    **default\_host** → **sap** → **bc** → **bsp** → **sap** → **swn**\_
    **message1**
  - Service for executing a user decision:

    **default\_host** → **sap** → **bc** → **bsp** → **sap** → **swn\_wiexecute**
  - Services for displaying or executing work items or displaying the Workflow inbox by using executable attachments:

    **default\_host** → **sap** → **bc** → **workflow** → **shortcut**

    **default\_host** → **sap** → **public** → **bc** → **workflow** → **shortcut**

## Process

**Minimum Administration and Configuration Settings**

If you want to administer the extended notifications just by using the view cluster, you must at least perform the following steps. You can also perform these steps from the administration application.

1. Choose
   **Development** → **Workflow** → **Administration** → **Basic Settings** → **Notifications** → **Configuring Extended Notifications** (transaction
   **SWNCONFIG**).
2. Define the required
   [selection schedules](559-selection-schedule.md).
3. Define the required
   [delivery schedules](560-delivery-schedule.md).
4. Define the required
   [subscriptions](557-subscription.md).

   You must define a least one subscription for each delivery schedule.
5. Define the required
   [general settings](561-general-settings.md).

   - SAP GUI for HTML:

     If you define the SAP GUI for HTML as the SAP GUI to use to display or execute work items in the
     **Subscription Settings** view, you must specify the ITS server in the
     **General Settings** view:

     - Subscription Settings:

       **SHOW\_ACTION\_DISPLAY\_AS** or
       **SHOW\_ACTION\_EXECUTE\_AS** =
       **LINK1**
     - General Settings:
       **WG\_HOST** = <
       `its_server`>
   - SAP GUI for Windows:

     If you define the SAP GUI for Windows as the SAP GUI to use to display or execute work items in the
     **Subscription Settings** view, you should specify a cross-company, unique LOGON\_ID for the parameter
     **SAPLOGON\_ID** in the
     **General Settings** view: Otherwise the system displays a logon window when the user navigates from a message to an SAP System.

     - Subscription Settings:

       **SHOW\_ACTION\_DISPLAY\_AS** or
       **SHOW\_ACTION\_EXECUTE\_AS** =
       **LINK2** or
       **ATTACH1**
     - General Settings:

       SAPLOGON\_ID = <
       `logon_id`>
   - Sender Address

     You can define the sender address for notifications in the
     **General Settings** view (parameter
     **SENDER\_ADRESS\_INT**). If you do not enter the sender address in the general settings, you must define a sender address for the user who executes the report
     **SWN\_SELSEN**.
6. Schedule a job for the report
   **SWN\_SELSEN**, which selects the work items and delivers the notifications.

   Only one report can be executed at a time.

   The user who executes the job must have authorization to send e-mails.
7. Schedule a send job (transaction
   **SCOT**).
8. If necessary, schedule a job for the report for deleting completed notifications (see also:
   [Report for Deleting Completed Notifications](583-report-for-deleting-completed-notifications.md)).

**Additional Configuration Options**

Restrict Tasks to Be Included

If you want to restrict the tasks for which notifications are created, you can define you own filter. To do so, also perform the following steps:

1. Define the required
   [filter](558-filters.md).
2. Integrate the filter in the relevant
   [selection schedules](559-selection-schedule.md).

General Settings

You can make additional settings in the
**General Settings** view, for example you can enter the text to be generated in the notification, or you can define the sender name, which is displayed in messages.

Task-Specific Subscriptions

If you want to define you own subscriptions for particular single-step tasks, proceed as follows:

1. Define a new
   [category](555-category.md).
2. Define a
   [filter](558-filters.md), which selects the work items for the required single-step task.

   Enter a new category in the filter so that the selected work items have this category.
3. Define the required
   [subscriptions](557-subscription.md) for the new category.
