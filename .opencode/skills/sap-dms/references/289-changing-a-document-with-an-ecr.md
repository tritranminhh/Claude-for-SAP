# Changing a Document with an ECR
Source: https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/1317b7d3a93c4763a041b49532666fd7/fde7e4535dd4414de10000000a174cb4.html?locale=en-US&version=2025.001

**Procedure**

1. Create an ECR. Choose **Engin.change req.** → **Create** → **from the** Engineering Change Management menu.
2. You see the following two additional fields on the change header: **System status** and **User status**. These fields contain the abbreviations of the statuses that have already been assigned to the change request.

   To display the status descriptions, choose **Status**.

   The system automatically sets the system status to **Created**. This system status is also copied to the change objects (for example, document) and displayed on the detail headers of the individual object management records.
3. Maintain the data in the change header.
4. Enter the indicators for the object types. You can only process one document if the indicators for the **Document** object type are set.
5. Enter the document that is affected by the change.

   To do this, go to the relevant object overview (for example, **Document:Overview** ) and choose **New entries**.
6. Enter the document.
7. Save the ECR.
