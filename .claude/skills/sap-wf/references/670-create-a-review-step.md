# Create a Review Step
Source: https://help.sap.com/docs/ABAP_PLATFORM_NEW/a602ff71a47c441bb3000504ec938fea/224fc1352f664ac39aceca04a8f01928.html?locale=en-US&version=202510.001

In addition to the main workflow, it is possible to have review steps that allow their recipients to observe the main flow.

## Context

These review steps are executed in a parallel workflow that starts and ends with the observed workflow. The review task shows the content of the
business object at runtime. The reviewer can't change the business object but observes the process only.

## Procedure

1. Start transaction SWDD\_SCENARIO, open your workflow scenario, and go to the **Activities** tab.
2. Choose the **Create New Entry** button.
3. Enter a **Unique Name**, a **Short Text**, and a **Description**.

   The unique name is a technical identifier that is not translated. It is used to access the artifact in exits and callback
   calls. You cannot change the unique name after confirming the popup. The short text and the description are translatable and
   are shown to users in the Manage Workflows app.
4. Under **What Do You Want to Create?** select **Review**.
5. In the **Review Task** field, select a task using the value help, then choose
   **Continue**.

   The task must use an object that supports one of the following interfaces:

   - IFREVW for BOR objects
   - IF\_SWF\_REVIEW\_TASK for ABAP classes

   The value help selects only tasks that meet this prerequisite.
6. Choose **Continue**.
7. On the **Control** screen, enter a title.

   The title is displayed in the inbox at runtime. You can enrich the title with runtime data and define up to 4 expressions as parameters. In
   the title, the ampersand &1 (...&4) is used as a placeholder. At runtime, the placeholders are replaced with actual
   runtime data, for example, the name of the user who has requested the leave.
8. On the **Control** tab, either choose **Generate** to automatically create a binding or
   choose the **Binding** button to manually create a binding.

   You define a data binding to assign the leading object to element \_WI\_OBJECT\_ID of the task container.

   The review step looks like a common activity but only supports neutral outcomes. Because a review step never starts an
   exception process.
9. Choose **Transfer and back** and then **Save**.
