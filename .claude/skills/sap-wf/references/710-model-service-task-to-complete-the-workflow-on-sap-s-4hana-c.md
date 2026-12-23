# Model Service Task to Complete the Workflow on SAP S/4HANA Cloud
Source: https://help.sap.com/docs/ABAP_PLATFORM_NEW/a602ff71a47c441bb3000504ec938fea/d16132251e0d44b7b30aca4cc1acf173.html?locale=en-US&version=202510.001

As the `workflow capability within the SAP Workflow Management service` doesn’t support the enterprise messaging
service, you must model an additional service task right before each end event for each workflow definition, that was started from SAP
S/4HANA.

## Prerequisites

- You have modeled a workflow. See [Modeling a Workflow](https://help.sap.com/docs/ABAP_PLATFORM_NEW/a602ff71a47c441bb3000504ec938fea/e157c391253b4ecd93647bf232d18a83.html?locale=en-US&version=202510.001).
- You have set scopes. See [Set Scopes for the Service Instance](709-set-scopes-for-the-service-instance.md "To set the necessary scopes, you must either install a new service interface with all scopes needed or you update an existing service interface.").

## Context

This task triggers the completion in the SAP S/4HANA Cloud tenant and must be called
exactly once.

![diagram](images/710-model-service-task-to-complete-the-workflow-on-sap-s-4hana-c-img1.png)

With this approach, cancellations on workflow instances directly from the `workflow capability` API aren’t communicated to the SAP S/4HANA Cloud
tenant.

## Procedure

1. Open the workflow that you have modeled in the workflow editor.
2. Select the service task, and go to the **DETAILS**
   tab.
3. Enter the following data:

   | Field | Value |
   | --- | --- |
   | Destination | Enter the name of the destination you’ve created in Cloud Foundry. |
   | Choose a Service from | **Others** |
   | Path | /sap/opu/odata/sap/SWF\_CPWF\_NOTIFICATION\_SRV/ProcessCompleted?workflowInstanceId='${info.workflowInstanceId}' |
   | HTTP Method | **POST** |
   | Path to XSRF Token | /sap/opu/odata/sap/SWF\_CPWF\_NOTIFICATION\_SRV/ |
