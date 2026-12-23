# Delivery Schedule
Source: https://help.sap.com/docs/ABAP_PLATFORM_NEW/a602ff71a47c441bb3000504ec938fea/4f3b145b5cc018c8e10000000a42189e.html?locale=en-US&version=202510.001

## Use

You use a delivery schedule to define when selected work items are delivered. The actual delivery process is performed by the report SWN\_SELSEN. You must schedule a corresponding job for this report to be executed. Furthermore, you must schedule a send job (see also:
[Report for Selecting and Delivering](581-report-for-selecting-and-delivering.md)). There are no naming conventions for schedules.

**Delivery Time/Date**

You can define your own schedules for different days of the week and times. Furthermore, you can define the time intervals within a certain time period during which the work items are to be delivered.

You define one
[subscription](557-subscription.md) for each schedule.

**Deactivating Schedules**

If you do not require a particular schedule at present, you can deactivate it by not specifying a week day. To activate a schedule again, simply enter the week day on which require the selection to be made.
