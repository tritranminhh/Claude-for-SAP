# Defining the Schedule for the Delivery of Notifications
Source: https://help.sap.com/docs/ABAP_PLATFORM_NEW/a602ff71a47c441bb3000504ec938fea/4f3b12b65cc018c8e10000000a42189e.html?locale=en-US&version=202510.001

## Context

You define the schedule for the delivery of notifications in the subscription. You can change this schedule at any time. For example, if the user wants to be notified more frequently, you can change the notification frequency accordingly in the subscription.

## Procedure



1. Open the subscription in the administration application.
2. On the
   **Schedule** tab page, define the required settings.
3. Check the schedule for the SWN\_SELSEN report (see also:
   [Report for Selection and Delivery](581-report-for-selecting-and-delivering.md)).

   Any changes to the schedule only take effect if the SWN\_SELSEN report is scheduled correctly. For example, if you want notifications to be delivered every hour, then the report must be executed at least once an hour as well.
