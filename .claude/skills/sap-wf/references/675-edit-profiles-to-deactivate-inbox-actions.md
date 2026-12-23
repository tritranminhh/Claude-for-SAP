# Edit Profiles to Deactivate Inbox Actions
Source: https://help.sap.com/docs/ABAP_PLATFORM_NEW/a602ff71a47c441bb3000504ec938fea/19d2b6b2b90347e58d1706b657c85356.html?locale=en-US&version=202510.001

## Context

You may not want to allow all available actions of a step in My Inbox for certain step types of a flexible workflow. Therefore, you can
deactivate actions for certain steps of a scenario.

## Procedure

1. To configure your ABAP system, access the Implementation Guide by choosing **SAP Menu** → **Tools** → **Customizing** → **IMG** → **Execute Project**. Then, choose the **Display SAP Reference IMG** button. Alternatively, enter transaction code
   `SPRO`.
2. In the Implementation Guide, choose **ABAP Platform** → **Application Server** → **Business Management** → **SAP Business Workflow** → **Flexible Workflow** → **Edit Profiles to Deactivate Inbox Actions**.
3. Expand the **Deactivation Profile** node.
4. Add a profile to the list using **New Entries** or select an existing entry.

   You can create multiple profiles for each scenario to cluster your action deactivations. Profiles allow you to simply activate
   and deactivate a set of action deactivations.
5. Uncheck the **Active** flag.
6. Save and leave activity.
