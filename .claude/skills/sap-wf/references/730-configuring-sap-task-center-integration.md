# Configuring SAP Task Center Integration
Source: https://help.sap.com/docs/ABAP_PLATFORM_NEW/a602ff71a47c441bb3000504ec938fea/5117f21ef28f4e698d99fe3fdbc1be2a.html?locale=en-US&version=202510.001

To process certain tasks the users must be able to navigate back from SAP Task Center
to your ABAP system. Therefore, you must configure details about your front-end
system.

## Procedure

1. To configure your ABAP system, choose **SAP Menu** → **Tools** → **Customizing** → **IMG** → **Execute Project**. Then, choose the **Display SAP Reference IMG** button. Alternatively, enter transaction code
   `SPRO`.

   To display the IMG, see [Displaying the Implementation Guide](https://help.sap.com/docs/ABAP_PLATFORM_NEW/a602ff71a47c441bb3000504ec938fea/521cd184dd2f491a9a4179edb66951c3.html?locale=en-US&version=202510.001).
2. In the Implementation Guide, choose **SAP Customizing Implementation Guide** → **ABAP Platform** → **Application Server** → **Business Management** → **SAP Business Technology Platform Integration** → **SAP Task Center Integration**.
3. Execute the activities under **SAP Task Center Integration**.
4. Execute the additional configuration task: [Maintain URL Settings](731-maintain-url-settings.md "To process certain tasks the users must be able to navigate back from SAP Task Center to your ABAP system. Therefore, you must configure details about your front-end system.").
5. Tunnel the request using, for example, the Cloud Connector. For installing and
   configuring a connection, see [Prepare SAP Cloud Connector and SAP S/4HANA for the SAP Task Center Connection](732-prepare-sap-cloud-connector-and-sap-s-4hana-for-the-sap-task.md) and the [Cloud Connector](https://help.sap.com/docs/ABAP_PLATFORM_NEW/a602ff71a47c441bb3000504ec938fea/cca91383641e40ffbe03bdc78f00f681.html?locale=en-US&version=202510.001) documentation.
6. In the SAP BTP cockpit, you need to create a destination to enable the communication to the ABAP system. Use the service user
   that you created for the inbound communication. See the [SAP Task Center documentation](https://help.sap.com/docs/ABAP_PLATFORM_NEW/a602ff71a47c441bb3000504ec938fea/08cbda59b4954e93abb2ec85f1db399d.html?locale=en-US&version=202510.001).
