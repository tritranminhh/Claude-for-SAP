# Configuring the Workflow Capability Integration
Source: https://help.sap.com/docs/ABAP_PLATFORM_NEW/a602ff71a47c441bb3000504ec938fea/f25a894c70dc443891bba846f8d15e29.html?locale=en-US&version=202510.001

You can enable the communication between your ABAP system and the `workflow capability within the SAP Workflow Management service`.

## Context

This scenario enables the applications of your ABAP system to extend their business processes by using the `workflow capability` in the Cloud Foundry environment. It allows the
provisioning of an API in your ABAP system to start and control workflow instances running on the `workflow capability`.

You set up the scenario using the following tasks:

## Procedure

1. To configure your ABAP system, choose **SAP Menu** → **Tools** → **Customizing** → **IMG** → **Execute Project**. Then, choose the **Display SAP Reference IMG** button. Alternatively, enter transaction code
   `SPRO`.
2. Choose **SAP Customizing Implementation Guide** → **ABAP Platform** → **Application Server** → **Business Management** → **SAP Business Technology Platform Integration** → **SAP Workflow Management Integration** → **Workflow Integration**.
3. Execute the activities under **Workflow Integration**.
4. Execute the additional configuration task:
   - [Determine Internal Host](706-determine-internal-host.md)

   To display the Customizing guide, see [Displaying the Implementation Guide](https://help.sap.com/docs/ABAP_PLATFORM_NEW/a602ff71a47c441bb3000504ec938fea/521cd184dd2f491a9a4179edb66951c3.html?locale=en-US&version=202510.001).
5. Tunnel the request using, for example, the Cloud Connector. For installing and configuring a connection, see the [Cloud Connector](https://help.sap.com/docs/ABAP_PLATFORM_NEW/a602ff71a47c441bb3000504ec938fea/cca91383641e40ffbe03bdc78f00f681.html?locale=en-US&version=202510.001) documentation.
6. Configure the prerequisites for the `workflow capability`, see [Create a Destination](708-create-a-destination.md "On the SAP BTP cockpit, you need to create a destination to enable the communication to the ABAP system.").
7. [Test the Workflow Integration](711-test-the-workflow-integration.md "Check whether the configuration for the workflow integration is set up correctly.").
