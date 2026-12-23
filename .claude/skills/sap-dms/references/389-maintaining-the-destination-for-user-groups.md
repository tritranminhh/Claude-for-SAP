# Maintaining the Destination for User Groups
Source: https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/1317b7d3a93c4763a041b49532666fd7/b56222e3b94648aa8f3e1e1649d38bf2.html?locale=en-US&version=2025.001

## Context

You must maintain the destination for your user groups.

## Procedure

1. Use transaction `IPDC\_CUST`.
2. Choose **New Entries**, and then enter a name for the user
   group.
3. Save your changes.
4. To add users or roles to the group, choose the group, and then double-click the
   node entry **Maintain User Roles**.
5. Choose **New Entries**, and then enter the users and roles
   as required.

   > **Note**
   >
   > Entering a role is optional.
6. Save your changes.
7. To map the destination to the user group, choose the user group, and then
   double-click the node entry **Maintain Parameters**.
8. Choose **New Entries**, and then edit the fields as
   mentioned in the following table:

   | Field | User Action |
   | --- | --- |
   | Attribute Name | Select `SAP Cloud Platform Destination` |
   | Attribute Value | Enter the name of the destination created in step 4 of the activity [Creating a Destination](388-creating-a-destination.md). |
   | For OAuth authentication, you must also maintain the following information: | |
   | OAuth 2.0 Client Profile | Enter the name of the OAuth client profile. |
   | OAuth 2.0 Client Configuration | Enter the name of the OAuth client configuration. |
9. Save your changes.
