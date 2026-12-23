# Set Scopes for the Service Instance
Source: https://help.sap.com/docs/ABAP_PLATFORM_NEW/a602ff71a47c441bb3000504ec938fea/2cebc6ff9d074679b281abef6ccf60c2.html?locale=en-US&version=202510.001

To set the necessary scopes, you must either install a new service interface with all scopes needed or you update an existing service
interface.

## Procedure

1. To update the workflow capability instance with the necessary scopes, save the following JSON file that specifies all necessary scopes:

   ```
   {
       "authorities": [
           "WORKFLOW_INSTANCE_START",
           "WORKFLOW_DEFINITION_GET",
           "WORKFLOW_INSTANCE_GET",
           "WORKFLOW_INSTANCES_UPDATE",
           "WORKFLOW_INSTANCE_CANCEL",
           "WORKFLOW_INSTANCE_GET_ERROR_MESSAGES",
           "WORKFLOW_INSTANCE_GET_CONTEXT",
           "WORKFLOW_INSTANCE_GET_EXECUTION_LOGS",
           "MESSAGE_SEND",
           "TASK_GET"
       ]
   }
   ```

   To set these scopes, see Update an existing service instance in [Enable Technical Authentication](https://help.sap.com/docs/ABAP_PLATFORM_NEW/a602ff71a47c441bb3000504ec938fea/e157c391253b4ecd93647bf232d18a83.html?locale=en-US&version=202510.001).
2. Model the workflow as described in [Developing Applications with Workflow Capability](https://help.sap.com/docs/ABAP_PLATFORM_NEW/a602ff71a47c441bb3000504ec938fea/e157c391253b4ecd93647bf232d18a83.html?locale=en-US&version=202510.001).
