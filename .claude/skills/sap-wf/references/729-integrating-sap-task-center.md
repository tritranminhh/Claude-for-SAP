# Integrating SAP Task Center
Source: https://help.sap.com/docs/ABAP_PLATFORM_NEW/a602ff71a47c441bb3000504ec938fea/1da230b82a984cda85d0041e13060a87.html?locale=en-US&version=202510.001

You can enable the communication between your ABAP system and SAP Task Center.

> **Note**
>
> The availability of the SAP Task Center integration is currently limited. For more information, see
> [2975987](https://me.sap.com/notes/2975987).

SAP Task Center is an infrastructure kernel service on SAP Business Technology Platform (SAP BTP), Cloud Foundry environment. It enables
business users to manage their workflow tasks in one place by integrating tasks from multiple SAP applications (cloud and on premise).

SAP Business Workflow provides an integration with SAP Task Center, exposing workflow tasks to the service so that they can be centrally
processed in SAP BTP.

## Prerequisites

- To provision the users in your ABAP system with the needed identifier for the integration with SAP Task Center, your ABAP
  system must be connected to an identity management system. This identity management system must use SCIM to provision users to
  the SAP Platform Identity Provider service for SAP BTP. This must be the same instance of the platform identity provider
  service to which your SAP Task Center instance is connected.
- You have set up My Inbox. See [App Implementation: My Inbox](https://help.sap.com/docs/ABAP_PLATFORM_NEW/a602ff71a47c441bb3000504ec938fea/8308e6d301d54584a33cd04a9861bc52.html?locale=en-US&version=202510.001).
