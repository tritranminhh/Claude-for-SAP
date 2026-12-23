# Maintaining the Destination for User Groups
Source: https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/1317b7d3a93c4763a041b49532666fd7/4177f4ac8fb2468b9252514bc2270867.html?locale=en-US&version=2025.001

## Context

You must maintain the destination for your user groups.

## Procedure

1. Use transaction `IPDC\_CUST`.
2. Choose **New Entries**, and then enter a speaking name for
   the user group.
3. Save your changes.
4. To add users or roles to the group, choose the group, and then double-click the node entry **Maintain User
   Roles**.
5. Choose **New Entries**, and then enter the SAP users and
   roles as required.

   > **Note**
   >
   > Entering a role is optional.
6. Save your changes.
7. To map the destination to the user group, choose the user group, and then double-click the node entry **Maintain
   Parameters**.
8. Choose **New Entries**, and then edit the fields as mentioned in the following table:

   | Field | User Action |
   | --- | --- |
   | Attribute Name | Choose `SAP Cloud Platform Destination` |
   | Attribute Value | Enter the name of the RFC destination created in step 4 of the activity [Creating a Destination](398-creating-a-destination.md). |
   | OAuth 2.0 Client Profile | Enter the name of the OAuth client profile. |
   | OAuth 2.0 Client Configuration | Enter the name of the OAuth client configuration.   > **Note** > > **Note** This field is not available in EHP systems. |

   > **Note**
   >
   > **Note**To create an OAuth Client Profile:
   > - Execute the transaction `SE80` to start the object navigator.
   > - Choose **Development Object** in the dropdown list.
   > - Under **Object Name**, right-click on **OAuth 2.0 Client Profiles** and
   > choose **Create** from the context menu.
   > - In the **Create OAuth 2.0 Client Profile** screen, enter the object name in
   > **Client Profile**.
   > - Choose the type of service provider as `HANA_CLOUD_PLATFORM`.
   > - Save your changes.To create an OAuth Client Configuration:
   > - Execute transaction `OA2C_CONFIG`.
   > - Click **Create**.
   > - Choose the OAuth Client Profile created in `SE80` in the **OAuth 2.0 Client
   > Profile** field.
   > - Enter the configuration name of your choice in **Configuration Name**.
   > > **Note**
   > >
   > > This field is not available in EHP systems.
   > - Enter the **OAuth 2.0 Client ID**.
   > - Click **OK**.
   > - Enter **Client Secret**.
   > - Enter **Authentication Endpoint** and **Token Endpoint**.
   > - Choose **Selected Grant Type** as `Current user related` or `Client
   > Credentials`.
   > > **Note**
   > >
   > > The `Client Credentials` option is not available in EHP systems.
   > - If the selected grant type is `Current user related`, select the **Grant Type** as
   > `Authorization Code`.
   > - Click **Save**.
   > > **Note**
   > >
   > > **Note**You can specify the client ID, client secret, authentication endpoint, and token endpoint information based on the values obtained while
   > > creating the service key for the Collaboration service instance.
   > > - **OAuth 2.0 Client ID** and **Client Secret**: You can find the
   > > `clientid` and `clientsecret` information in the
   > > `uaa` section of the service key.
   > > - **Authentication Endpoint** and **Token Endpoint**:
   > > - Do not use the prefix `http://` or `https://` while
   > > specifying the **Authentication Endpoint** and **Token
   > > Endpoint** information.
   > > - In **Authentication Endpoint**, enter the `url` obtained
   > > in the `uaa` section of the service key followed by
   > > `/oauth/authorize`.
   > > - In **Token Endpoint**, enter the `url` obtained in the
   > > `uaa` section of the service key followed by `/oauth/token`
   > >.For more information, see the SAP Note [3107334](https://me.sap.com/notes/3107334), [Creating Service Instances in Cloud Foundry](https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/1317b7d3a93c4763a041b49532666fd7/09cc82baadc542a688176dce601398de.html?locale=en-US&version=2025.001), and [Creating Service Keys in Cloud Foundry](https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/1317b7d3a93c4763a041b49532666fd7/09cc82baadc542a688176dce601398de.html?locale=en-US&version=2025.001). Please note that while performing the steps in
   > > the task [Creating Service Instances in Cloud Foundry](https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/1317b7d3a93c4763a041b49532666fd7/09cc82baadc542a688176dce601398de.html?locale=en-US&version=2025.001), the step 3f to configure instance
   > > parameters is mandatory and not optional.
   > > **Note**
   > >
   > > To upload documents from SAP DMS to the Collaboration or to download documents from the Collaboration to SAP DMS, you must request for an
   > > OAuth 2.0 token. To generate this token, execute the transaction `OA2C_GRANT`.
9. Save your changes.
