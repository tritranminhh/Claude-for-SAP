# Create a Step for Exception Handling
Source: https://help.sap.com/docs/ABAP_PLATFORM_NEW/a602ff71a47c441bb3000504ec938fea/e6fd4f6a4c0c426cabfca2ea9dfc3116.html?locale=en-US&version=202510.001

Activities with a negative outcome might require an exception handling in the flexible workflow runtime. This exception handling can be a
rework step.

## Context

You want to create an activity in a scenario that can be selected in the Manage Workflows app for exception handling. This activity
can't be used as a common workflow step.

## Procedure

1. Start transaction SWDD\_SCENARIO, open your workflow scenario, and go to the **Activities** tab.
2. Choose the **Create New Entry** button.
3. Enter a **Unique Name**, a **Short Text**, and a **Description**.
4. Under **What Do You Want to Create?** select the **Activity** flag.
5. Set the **Exposed only for exception handling** flag, then choose **Confirm**.

   You can only set this flag while creating the step.
6. On the **Control** tab under **Agents**, select an **Expression**,
   usually the workflow initiator.
7. Choose **Transfer and back** and then **Save**.
8. On the **Action Results** tab, filter the action results for outcome action results that are exposed solely
   for exception handling in the Manage Workflows app.
   1. Set the **Filter actions on activity level** flag.
   2. To deactivate an action, delete the active flag by clicking it. At least one action must remain.
   3. To activate all actions again, deselect the **Filter actions on activity level** flag.
9. On the **Properties** tab, you can deselect the **Exposed only for exception handling**
   flag. The property is called **sap.bc.bmt.wfm.flex.outcome.activity**.
