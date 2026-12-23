# Create an Activity
Source: https://help.sap.com/docs/ABAP_PLATFORM_NEW/a602ff71a47c441bb3000504ec938fea/bc7a454591174f96b56459aafbf7394e.html?locale=en-US&version=202510.001

Activities are pre-defined steps that are available to model a workflow using the Manage Workflow app.

## Procedure

1. Start transaction SWDD\_SCENARIO, open your workflow scenario, and go to the **Activities** tab.
2. Choose the **Create New Entry** button.
3. Enter a **Unique Name**, a **Short Text**, and a **Description**.

   The unique name is a technical identifier that is not translated. It is used to access the artifact in exits and callback
   calls. You cannot change the unique name after confirming the popup. The short text and the description are translatable and
   are shown to users in the Manage Workflows app.
4. Under **What Do You Want to Create?** select the **Activity** flag.
5. In the **Task** field, use the value help.
6. On the popup, enter the object type and method of the leading object. Then choose **Find** and select 1 task.
7. Choose **Continue**.
8. On the **Control** tab, either choose **Generate** to automatically create a binding or choose the
   **Binding** button to manually create a binding.

   You define a data binding to assign the leading object to element \_WI\_OBJECT\_ID of the task container.
9. Under **Task Properties**, set the **Agent Assignment** LED. The task must be classified as
   general.
10. Choose **Transfer and back** and then **Save**.
