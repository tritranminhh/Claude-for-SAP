# Assign Condition Parameters
Source: https://help.sap.com/docs/ABAP_PLATFORM_NEW/a602ff71a47c441bb3000504ec938fea/30f1526430e44089b3849d4012274101.html?locale=en-US&version=202510.001

Provide value help for entering condition parameter values in the modeling apps Manage Workflow and Reusable Workflow
Component.

## Procedure

1. Start transaction SWDD\_SCENARIO, open your workflow scenario, and go to the **Conditions** tab.
2. In the **Conditions** table, double-click the number in the **Parameter** column.
3. If a gray bubble is displayed in the popup in the **Help** column, there is no value help yet. You can define
   it from here.

   If a green bubble is displayed, the value help already exists.

   The value help belongs to the type name within a scenario. If there is value help for a type name, all parameters with the same
   type name have this same value help.
4. On the **Value Help** tab, enter the **Service**, the **Entity**, and
   the **Property** for each type name.

   Using the **Validation** column, you decide if the entered values are validated against the value help
   service you have defined.

   These settings are used for all parameters with the same type name within a scenario. You can't delete an entry as long as the
   type name is used in any parameter. When a scenario is saved or reloaded, the value help settings of non-existing type names
   are removed automatically.
5. Choose **Confirm** on the popup, then choose **Save**.
