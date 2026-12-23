# Create a Destination
Source: https://help.sap.com/docs/ABAP_PLATFORM_NEW/a602ff71a47c441bb3000504ec938fea/5232d569d23b4c109834b688e2e2f4d5.html?locale=en-US&version=202510.001

On the SAP BTP cockpit, you need to create a destination to enable the communication to the ABAP system.

## Procedure

1. In the SAP BTP cockpit, navigate to your subaccount. See [Navigate to Orgs and Spaces](https://help.sap.com/docs/ABAP_PLATFORM_NEW/a602ff71a47c441bb3000504ec938fea/e275296cbb1e4d5886fa38a2a2c78c06.html?locale=en-US&version=202510.001).
2. Choose **Connectivity** → **Destinations.**.
3. Choose **New Destination**, and enter the following
   data:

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
