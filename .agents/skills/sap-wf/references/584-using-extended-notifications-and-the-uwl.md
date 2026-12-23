# Using Extended Notifications and the UWL
Source: https://help.sap.com/docs/ABAP_PLATFORM_NEW/a602ff71a47c441bb3000504ec938fea/4f3af0bd60a818c9e10000000a42189e.html?locale=en-US&version=202510.001

## Use

If you want to use extended notifications
**and** the Universal Worklist (UWL) at the same time, you need to make the appropriate configuration settings. You can do this in the following ways:

- Create the configuration settings automatically

  To do so, execute the report RSWNUWLSEL once. The report creates the configuration settings automatically and you then only have to define the schedules manually. SAP recommends this procedure.
- Create the configuration settings manually

  Alternatively, you can create the configuration settings manually. The procedure for this is described in the following pages. If you choose this option, you must follow the order of the steps exactly as they are described and only use the names specified.

  The UWL uses a separate mechanism to display the selected work items. Consequently, you do not need to enter any details about message templates, subscriptions, delivery schedules, and so on.

**Create the Configuration Settings Automatically**

1. Execute the report RSWNUWLSEL once.

   The
   **Select Work Items** screen appears.
2. Select
   **Reset Configuration** as the mode and
   **FULL Filter** as the filter.

   The report selects the work items and creates the configuration settings.
3. Open the view cluster for configuring notifications (see also:
   [Configuring Notifications (View Cluster)](553-configuring-notifications-view-cluster.md)).

   You cannot use the browser-based administration application for these steps.
4. Choose
   **UWL** as the scenario and
   **UWL\_STANDARD** as the category.
5. Define the schedule for the selection (see also:
   [Selection Schedule](559-selection-schedule.md)).
6. Schedule report SWN\_SELSEN to run as usual (see also:
   [Report for Selection and Delivery](581-report-for-selecting-and-delivering.md)).

**Create the configuration settings manually**

1. Open the view cluster for configuring notifications (see also:
   [Configuring Notifications (View Cluster)](553-configuring-notifications-view-cluster.md)).
2. Define the following scenario:

   - Scenario ID:
     `UWL`
   - Description: Used-defined, for example
     `Scenario for Provision of Work Items in the UWL`
   - Standard category:
     **UWL\_STANDARD**
   - Handler:
     `CL_SWN_SCENARIO_WORKFLOW`
3. Define the following category (see also:
   [Category](555-category.md)):

   - Scenario ID:
     `UWL`
   - Category ID:
     `UWL_STANDARD`
   - Description: Used-defined, for example
     `Standard Category for Provision of Work Items in the UWL`
   - Required Reliability
     **Undefined**
   - Collective message:
     **Not supported**
   - Notification Priority: Select the blank line.
   - Delete After Sending: Do
     **not** select this field.
   - Category Handler:
     `CL_SWN_CATEGORY`
   - Notification Handler:
     `CL_SWN_NOTIF_WORKFLOW`
   - User Handler:
     `CL_SWN_USER_STD`
4. Do
   **not** assign
   **any** message templates or subscriptions.
5. Define the filter parameters:

   To be able to select the filter parameters when defining the filter, you need to define them first. Call transaction SM30 and in the SWN\_FILTPARV view, define the delta parameters as follows:

   - Scenario:
     **UWL**
   - Filter parameter:
     `DELTA`
   - Description: Used-defined, for example
     `Select New and Changed Work Items Only`
   - Data element name:
     **SWN\_DELTAREAD**
   - Label: Delta
6. Define the filters (see also:
   [Filter](558-filters.md)):

   |  |
   | --- |
   | Define the basic data of the FULL filter: |
   | - Scenario:   **UWL** - Filter ID:   `UWL_FULL` - Description: User-defined, for example Select All Work Items of All Tasks - Delete Old Notifications: Do   **not** select this field. - Main Filter: Leave this field blank. - Category:   **UWL\_STANDARD** |

   |  |
   | --- |
   | Define the filter settings of the FULL filter: |
   | - Scenario:   **UWL** - Filter:   `UWL_FULL` - Parameter:   **DELTA** - Index:   `0` - Value: Leave this field blank. |

   |  |
   | --- |
   | Define the basic data of the delta filter: |
   | - Scenario:   **UWL** - Filter: UWL\_DELTA - Description: Used-defined, for example   `Select Only New and Changed Work Items of All Tasks`. - Delete Old Notifications: Do   **not** select this field. - Main Filter:   **UWL\_FULL** - Category:   **UWL\_STANDARD** |

   |  |
   | --- |
   | Define the filter settings of the delta filter: |
   | - Scenario:   **UWL** - Filter:   `UWL_DELTA` - Parameter:   **DELTA** - Index:   `0` - Value:   `X` |
7. Define the selection schedule (see also:
   [Selection Schedule](559-selection-schedule.md)).

   |  |
   | --- |
   | Define the schedule for the FULL filter: |
   | - Scenario:   **UWL** - Schedule Selection:   **UWL\_FULL** - Description: User-defined, for example   `Schedule for FULL Filter` - Filter:   **UWL\_FULL** - Weekdays:   **All** - Time From: User-defined, for example   `05:00:00` - Time Until: User-defined, for example   `00:00:00` - Time zone: <your time zone> - Interval (Minutes):   `0`  You usually define the schedule for the FULL filter so that it is executed once or twice a day. |

   |  |
   | --- |
   | Define the schedule for the delta filter: |
   | - Scenario:   **UWL** - Schedule Selection:   **UWL\_DELTA** - Description: User-defined, for example   `Schedule for DELTA Filter` - Filter:   **UWL\_ DELTA** - Weekdays:   **All** - Time From: User-defined, for example   `00:01:00` - Time Until: User-defined, for example   `23:59:00` - Time zone: <your time zone> - Interval (Minutes): User-defined, for example   `1`  The shorter the interval, the more up-to-date the data in the UWL is. However, the load on the system also increases. |
8. Do
   **not** define a schedule for delivery,
   **a** handler assignment, or
   **any** message templates.
9. Schedule report SWN\_SELSEN (and
   **not** RSWNUWLSEL).
