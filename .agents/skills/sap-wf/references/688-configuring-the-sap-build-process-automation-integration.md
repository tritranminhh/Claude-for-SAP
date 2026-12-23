# Configuring the SAP Build Process Automation Integration
Source: https://help.sap.com/docs/ABAP_PLATFORM_NEW/a602ff71a47c441bb3000504ec938fea/0ceeac37dd544208b73fe2761dd4fa72.html?locale=en-US&version=202510.001

You can enable the communication between ABAP system and `SAP Build Process Automation`.

## Prerequisites

- You have created an `SAP Build Process
  Automation` instance and service key on the `SAP BTP` cockpit of your subaccount.
- If you are using a shared environment, not the "Public" environment (for which the usage is
  deprecated) you need to update the service instance.
- For this, you must add an API Key for your shared environment and store the API
  key together with the environment ID in the service instance.
- For more information, see:

  - [Add API Keys to an
    Environment](https://help.sap.com/docs/build-process-automation/sap-build-process-automation/add-api-keys?version=Cloud&locale=en-US)
  - [Update a Service Instance](https://help.sap.com/docs/build-process-automation/sap-build-process-automation/update-service-instance?version=Cloud&locale=en-US)

## Context

Set up the scenario using the following tasks:

## Procedure

1. To configure your ABAP system, choose **SAP Menu** → **Tools** → **Customizing** → **IMG** → **Execute Project**. Then, choose the **Display SAP Reference IMG** button. Alternatively, enter transaction code
   `SPRO`.
2. Choose **SAP Customizing Implementation Guide** → **ABAP Platform** → **Application Server** → **Business Management** → **SAP Business Technology Platform Integration** → **SAP Build Process Automation Integration**.
3. Execute the activities under **SAP Build Process Automation Integration**.
4. Execute the additional configuration task:

   [Determine Internal Host](689-determine-internal-host.md)

   To display the Customizing guide, see [Displaying the Implementation Guide](https://help.sap.com/docs/ABAP_PLATFORM_NEW/a602ff71a47c441bb3000504ec938fea/521cd184dd2f491a9a4179edb66951c3.html?locale=en-US&version=202510.001).
5. Tunnel the request using, for example, the Cloud Connector. For installing and configuring a connection, see the [Cloud Connector](https://help.sap.com/docs/ABAP_PLATFORM_NEW/a602ff71a47c441bb3000504ec938fea/cca91383641e40ffbe03bdc78f00f681.html?locale=en-US&version=202510.001) documentation.
6. Configure the prerequisites for the `SAP Build Process Automation`, see [Create a Destination](691-create-a-destination.md "In the SAP BTP cockpit, you need to create destinations to enable the communication to the ABAP system.").
7. Set the scopes for the service instance, see [Set Scopes for the Service Instance](693-set-scopes-for-the-service-instance.md "To use the workflow capability of SAP Build Process Automation, it's necessary to set the required scopes. You must either install a new service interface with all scopes needed or you update an existing service interface.").
