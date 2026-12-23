# Create a User Decision for an Approval Step
Source: https://help.sap.com/docs/ABAP_PLATFORM_NEW/a602ff71a47c441bb3000504ec938fea/2c88ad2b016243089de541411e1b4d4b.html?locale=en-US&version=202510.001

User decisions are pre-defined steps that are available to model a workflow using the Manage Workflow app.

## Procedure

1. Start transaction SWDD\_SCENARIO, open your workflow scenario, and go to the **Activities** tab.
2. Choose the **Create New Entry** button.
3. Enter a **Unique Name**, a **Short Text**, and a **Description**.

   The unique name is a technical identifier that is not translated. It is used to access the artifact in exits and callback
   calls. You cannot change the unique name after confirming the popup. The short text and the description are translatable and
   are shown to users in the Manage Workflows app.
4. Under **What Do You Want to Create?** select the **User decision** flag.
5. Choose **Continue**.
6. On the **Decision** screen, enter a title.

   The title is displayed in the inbox at runtime. You can enrich the title with runtime data and define up to 4 expressions as parameters. In
   the title, the ampersand &1 (...&4) is used as a placeholder. At runtime, the placeholders are replaced with actual
   runtime data, for example, the name of a user who has requested a leave.
7. Enter the decision options.

   | Decision Text | Outcome Name | Outcome ID | Nature |
   | --- | --- | --- | --- |
   | Used for the buttons at runtime. It is translatable. | Used for the successor nodes (technical reasons). | Used for callbacks. | Determines:  - The color of the My Inbox decision button - The default behavior of the workflow if not defined otherwise in the scenario runtime   class. |

   The following options are available for **Nature**:

   | Nature | Workflow Execution | My Inbox |
   | --- | --- | --- |
   | Positive | Next workflow step is executed. | Default is a green button, unless more than one positive outcome is defined. |
   | Neutral | Next workflow step is executed. | Default is a gray button. |
   | Negative | The exception handling as defined in the workflow (Manage Workflows app) is followed. The default is to cancel the workflow. | Default is a red button. |
8. Choose **Transfer and back** and then **Save**.
