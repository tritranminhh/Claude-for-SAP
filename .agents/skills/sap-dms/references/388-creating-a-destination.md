# Creating a Destination
Source: https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/1317b7d3a93c4763a041b49532666fd7/958d25c4ae1844be89d43955d3e0b876.html?locale=en-US&version=2025.001

## Context

You must create a destination in the system to be able to connect to your subaccount in SAP Business Technology Platform (BTP) where you are
working with collaborations.

## Procedure

1. Use transaction `SM59`.
2. Choose the node entry **HTTP Connections to External
   Server**.
3. Choose **Create**.
4. Enter an RFC destination name and description.

   > **Note**
   >
   > Make a note of the destination name. You will use this name in a later
   > step.
5. In the **Technical Settings** tab, under **Target System
   Settings**, enter the host details.

   > **Note**
   >
   > The URL has the `smd-<tenantId>.<host>` pattern,
   > where host depends on your region.
   > For more information on hosts, go to [SAP Help Portal](http://help.sap.com), and see under **SAP Business Technology Platform** → **Basic Platform Concepts** → **Regions**.
6. In **Path Prefix**, enter the value
   `/mcm/b/json`.
7. Choose the **Logon & Security** tab.
8. Under **Logon Procedure**, choose an option under
   **Logon with User**.
9. To test the connection, choose **Connection Test**.

   > **Note**
   >
   > For OAuth authentication, select **Do not use a user** in the **Logon &
   > Security** tab.
10. Navigate back to the previous screen and save your changes.
