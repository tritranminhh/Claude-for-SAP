# Create an Extension Workflow Activity
Source: https://help.sap.com/docs/ABAP_PLATFORM_NEW/a602ff71a47c441bb3000504ec938fea/fca7a1eef91241e5a894b7aa240ff2a0.html?locale=en-US&version=202510.001

An activity that starts an external workflow, one that is executed by the workflow capability within the SAP Workflow Management, and
waits until this workflow is completed.

## Context

The step is a shell for a workflow that will be executed in the workflow capability. Once the step is added to a workflow definition in
the Manage Workflows app, the definition ID of the workflow created in the workflow capability needs to be provided.

The definition ID of the workflow created using the capability workflow is entered in the Manage Workflows app. Therefore, it is usually unknown
to the application developer. The application developer prepares an extension workflow step, to make this feature available for a
scenario. The developer defines a unique name, short text, and description only. Then, the corresponding task is TS77408476. It uses
the CL\_SWF\_FLEX\_RUN\_CPWF\_HANDLE=>START\_CP\_WORKFLOW ABAP class method to start the extension workflow. The
CL\_SWF\_FLEX\_RUN\_CPWF\_CALLBACK ABAP class is used as a callback class. It raises the termination event when the extension workflow is
completed.

The task is read only. The scenario developer cannot change it.

## Procedure

1. Start transaction SWDD\_SCENARIO, open your workflow scenario, and go to the **Activities** tab.
2. Choose the **Create New Entry** button.
3. Enter a **Unique Name**, a **Short Text**, and a **Description**.

   The unique name is a technical identifier that is not translated. It is used to access the artifact in exits and callback
   calls. You cannot change the unique name after confirming the popup. The short text and the description are translatable and
   are shown to users in the Manage Workflows app.
4. Under **What Do You Want to Create?** select the **Activity** flag.
5. Select the **Extension** field.
6. Choose **Continue**.
7. On the **Outcomes** tab, choose **Create new outcome**.

   ![diagram](images/671-create-an-extension-workflow-activity-img1.jpg)

   The outcomes determine the next step in a flexible workflow. The result of the extension workflow is mapped to the possible outcomes.
   Technically, the extension workflow result is stored in the CPWF\_RESULT element of the work item container. It is compared to
   the outcome IDs. If no outcome ID fits, then the step goes into ERROR.
8. Choose **Transfer and back** and then **Save**.
