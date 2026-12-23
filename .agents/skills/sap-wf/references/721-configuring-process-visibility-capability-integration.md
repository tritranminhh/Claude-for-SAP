# Configuring Process Visibility Capability Integration
Source: https://help.sap.com/docs/ABAP_PLATFORM_NEW/a602ff71a47c441bb3000504ec938fea/c51b631cee084474b40b246b7e3b0422.html?locale=en-US&version=202510.001

You can enable the communication between your ABAP system and the `process visibility capability within the SAP Workflow Management service`.

## Context

This scenario enables your ABAP system applications to extend their business processes by using the `process visibility capability` in the Cloud Foundry environment. It allows the
provisioning of an API in your ABAP system to use the `process visibility capability`.

## Procedure

1. To configure your ABAP system, access the Implementation Guide by choosing **SAP Menu** → **Tools** → **Customizing** → **IMG** → **Execute Project**. Then choose the **Display SAP Reference IMG** button. Alternatively, enter transaction code
   `SPRO`.
2. In the Implementation Guide, choose **SAP Customizing Implementation Guide** → **ABAP Platform** → **Application Server** → **Business Management** → **SAP Business Technology Platform Integration** → **SAP Workflow Management Integration** → **SAP Process Visibilty Service Integration**.

   To display the guide, see [Displaying the Implementation Guide](https://help.sap.com/docs/ABAP_PLATFORM_NEW/a602ff71a47c441bb3000504ec938fea/521cd184dd2f491a9a4179edb66951c3.html?locale=en-US&version=202510.001).
3. Execute the activities under **SAP Process Visibilty Service Integration**.
4. Tunnel the request using, for example, the Cloud Connector. For installing and configuring a connection, see the [Cloud Connector](https://help.sap.com/docs/ABAP_PLATFORM_NEW/a602ff71a47c441bb3000504ec938fea/cca91383641e40ffbe03bdc78f00f681.html?locale=en-US&version=202510.001) documentation.
5. In the SAP BTP cockpit, you need to create a destination to enable the communication to the your ABAP system. Use the service
   user that you created for the inbound communication. See the `process visibility capability` documentation.
