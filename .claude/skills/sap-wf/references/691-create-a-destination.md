# Create a Destination
Source: https://help.sap.com/docs/ABAP_PLATFORM_NEW/a602ff71a47c441bb3000504ec938fea/3c1c6249b4234910b46c3e9ec2358dcb.html?locale=en-US&version=202510.001

In the `SAP BTP` cockpit, you need to create destinations to enable the
communication to the ABAP system.

## Procedure

1. In the `SAP BTP` cockpit, navigate to your subaccount. See [Navigate to Orgs and Spaces](https://help.sap.com/docs/ABAP_PLATFORM_NEW/a602ff71a47c441bb3000504ec938fea/65de2977205c403bbc107264b8eccf4b.html?locale=en-US&version=202510.001).
2. Choose **Connectivity** → **Destinations.**.
3. Choose **New Destination** → **Blank Template**, and enter the following data:

   Process Visibility Capability

   | Field | Value |
   | --- | --- |
   | Name | Enter the destination name. |
   | Type | Select **HTTP**. |
   | Description | Enter a description. |
   | URL | URL for the ABAP system.  The virtual host and port as in the mapping inside the Cloud Connector App (only HTTP instead of HTTPS). |
   | Proxy Type | **OnPremise** |
   | Authentication | Select **BasicAuthentication**. |
   | User | Set the user to the client ID as specified for the inbound communication. |
   | Password | Set the password to the secret. |
4. Save your entries.
