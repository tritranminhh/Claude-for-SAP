# Edit Decision Reasons
Source: https://help.sap.com/docs/ABAP_PLATFORM_NEW/a602ff71a47c441bb3000504ec938fea/ebd3c3a98cd44a4999645927ed615707.html?locale=en-US&version=202510.001

## Prerequisites

At least one flexible workflow scenario with at least one decision step is available in the system.

## Context

A decision reason allows a task processor to select a predefined reason for his decision in the task completion UI. By default, no decision
reasons are configured and users cannot select reasons in the task completion UIs. If a reason is defined for a decision alternative,
users must select a reason in the task completion UIs.

## Procedure

1. To configure your ABAP system, access the Implementation Guide by choosing **SAP Menu** → **Tools** → **Customizing** → **IMG** → **Execute Project**. Then, choose the **Display SAP Reference IMG** button. Alternatively, enter transaction code
   `SPRO`.
2. In the Implementation Guide, choose **ABAP Platform** → **Application Server** → **Business Management** → **SAP Business Workflow** → **Flexible Workflow** → **Edit Decision Reasons**.
3. Expand the **Define Scenario** node.
4. Add a scenario to the list or select an existing entry.
5. Double-click the **Define Decision Reasons** node.

   Example:

   | Scenario | Decision Reason ID | Reason Text |
   | --- | --- | --- |
   | WS77400758 | CHEAPER\_ALT | Please choose a cheaper alternative. |
6. Double-click the **Define Decision Reason Links** node.

   A list of the scenario steps and decision alternatives is displayed. The defined decision reasons are applied to the steps and
   alternatives. At first, the list is empty.
7. Create links as needed.

   Example:

   | Scenario | Step Type | Decision ID | Decision Reason ID |
   | --- | --- | --- | --- |
   | WS77400758 | approvePO | 0001 | CHEAPER\_ALT |
8. Save and leave activity.
