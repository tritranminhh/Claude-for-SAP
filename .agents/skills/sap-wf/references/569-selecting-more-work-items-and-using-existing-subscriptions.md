# Selecting More Work Items and Using Existing Subscriptions
Source: https://help.sap.com/docs/ABAP_PLATFORM_NEW/a602ff71a47c441bb3000504ec938fea/4f3c3712944e2b93e10000000a42189e.html?locale=en-US&version=202510.001

## Use

If you have already defined subscriptions for a particular category, you can reuse them for additional work items. This might be useful if a new Workflow is set up in your system and users are also to be notified about its work items as well, for example.

If these additional work items are to be selected at the same time, add the relevant single-step tasks to the existing selection.

If the additional work items are to be selected at a different time, define a new selection with a different schedule. It might be useful to have a different schedule for selection in this case to help distribute the system load better. To be able to use the existing subscriptions for the new selection, specify the category on which the subscriptions are based in the new selection.

## Procedure

**Extending an Existing Selection**

1. Open the existing selection in the administration application.
2. On the
   **Tasks** tab page, specify the additional single-step tasks.

**Defining a New Selection**

1. Create a new selection in the administration application.
2. On the
   **Basic Data** tab page, select the category on which the existing subscriptions are based.
3. On the
   **Schedule** tab page, define the schedule for the selection.
