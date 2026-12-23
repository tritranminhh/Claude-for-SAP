# Notification Administration (Browser)
Source: https://help.sap.com/docs/ABAP_PLATFORM_NEW/a602ff71a47c441bb3000504ec938fea/4f30f2058442278ae10000000a42189d.html?locale=en-US&version=202510.001

## Use

You can use a browser-based BSP application (
**Business Server Page**) to administer extended notifications. The administration application enables you to execute all required steps easily.

Note that the administration application can only be opened by
**one** user at a time for write-to purposes.

A view cluster is also available for any additional requirements (see also:
[Configuring Notifications (View Cluster)](553-configuring-notifications-view-cluster.md). You can also use the view cluster if your system does not support the browser-based administration application.

## Prerequisites

- You are able to send e-mails or SMS (by using SAPconnect or Business Communications Services, for example).
- The
  **SAP Web Application Server** must be configured for BSP applications.
- You must have the relevant transport authorization for transaction
  **SWNCONFIG**.
- You have activated the following services in transaction SICF (HTTP Service Hierarchy Maintenance).

  - Service for calling the administration application:

    **default\_host** → **sap** → **bc** → **bsp** → **sap** → **swn\_config**
  - Service for creating message contents:

    **default\_host** → **sap** → **bc** → **bsp** → **sap** → **swn\_message1**
  - Service for executing a user decision:

    **default\_host** → **sap** → **bc** → **bsp** → **sap** → **swn\_wiexecute**
  - Services for displaying or executing work items or displaying the Workflow inbox by using executable attachments:

    **default\_host** → **sap** → **bc** → **workflow** → **shortcut**

    **default\_host** → **sap** → **public** → **bc** → **workflow** → **shortcut**

## Process

1. Open the administration application.

   To do so, choose
   **Development** → **Administration** → **Workflow** → **Administration** → **Basic Settings** → **Notifications** → **Administration of Extended Notifications (Browser)** (transaction
   **SWNADMIN**).
2. [Defining the Category](548-defining-the-category.md)

   If later you want to define different subscriptions for work items of particular tasks, define corresponding categories as the basis for these subscriptions.
3. [Defining the Selection](549-defining-the-selection.md)

   You define which work items are to be included and when the selection is to take place. Furthermore, you define the category to which the work items will be assigned.
4. [Defining Subscriptions](550-defining-subscriptions.md)

   You define who receives notifications for work items of a particular category and when, how the messages are structured, and whether they are sent as an e-mail or SMS.
5. [Defining the General Settings](551-defining-the-general-settings.md)

   You have the option of customizing the standard text that is used for creating messages, for example.
6. [Scheduling the Report for Selection and Delivery](581-report-for-selecting-and-delivering.md)

   The actual selection of work items or delivery of notifications is performed by the report
   **SWN\_SELSEN**. To execute the report you need to schedule a corresponding job.
7. [Scheduling the Report for Deleting Completed Notifications](583-report-for-deleting-completed-notifications.md)

   To stop the database from expanding too rapidly, you can schedule a report to delete completed notifications as a background job or you can execute it immediately.
