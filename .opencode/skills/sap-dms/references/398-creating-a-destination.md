# Creating a Destination
Source: https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/1317b7d3a93c4763a041b49532666fd7/811f313b59fd4e2d8fb76bd05fbb64d6.html?locale=en-US&version=2025.001

## Context

You must create a destination in the system to be able to connect to your subaccount in SAP Business Technology Platform (BTP) where
you are working with collaborations.

## Procedure

1. Use transaction `SM59`.
2. Choose the node entry **HTTP Connections to External Server**.
3. Choose **Create**.
4. Enter an RFC destination name and description.

   > **Note**
   >
   > Make a note of the destination name. You will use this name in a later step.
5. Choose **Connection Type** as **HTTP connection to external server**.
6. In the **Technical Settings** tab, under **Target System Settings**, enter the
   **Host** details.

   > **Note**
   >
   > In the **Host** field, enter the host name from the collaboration service URL. You can obtain this information from
   > the service key that you create for the Collaboration service instance. In the `endpoints` section of
   > the service key, copy the value of the `collab-service-url` in the `url` parameter
   > without the prefix `http://` or `https://`.
   > For more information, see the SAP Note
   > [3107334](https://me.sap.com/notes/3107334), [Creating Service Instances in Cloud Foundry](https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/1317b7d3a93c4763a041b49532666fd7/09cc82baadc542a688176dce601398de.html?locale=en-US&version=2025.001), and [Creating Service Keys in Cloud Foundry](https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/1317b7d3a93c4763a041b49532666fd7/09cc82baadc542a688176dce601398de.html?locale=en-US&version=2025.001). Please note that while performing the steps in the
   > task [Creating Service Instances in Cloud Foundry](https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/1317b7d3a93c4763a041b49532666fd7/09cc82baadc542a688176dce601398de.html?locale=en-US&version=2025.001), the step 3f to configure instance parameters is
   > mandatory and not optional.
7. Enter `/cmis` in **Path Prefix**.
8. Check the box to activate the SSL configuration.
9. Save your changes.
