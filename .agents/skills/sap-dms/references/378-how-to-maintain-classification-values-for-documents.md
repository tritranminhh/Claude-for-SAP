# How to Maintain Classification Values for Documents
Source: https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/1317b7d3a93c4763a041b49532666fd7/f762f4a677534dea91aabd0edeb01ae5.html?locale=en-US&version=2025.001

## Use

You can edit the classification information for a document in the `SAP Document Management Service, Application Option`. When you
upload a document in the `SAP Document Management Service, Application Option`, the default class configured for the
document type in the Customizing is automatically assigned.

> **Note**
>
> The default class for the document type is maintained in the following path in Customizing in SAP `S/4HANA`: **SAP Customizing Implementation Guide** → **Cross-Application Components** → **Document Management** → **Control Data** → **Define DMS Document Types**.

To assign a different class to your document, you must navigate to the DMS application in SAP `S/4HANA` from the Properties window of the document and make the required
changes.

## Procedure

1. Select a DMS file repository.

   The file repository is displayed with its respective folder information as maintained in SAP S/4HANA.
2. Navigate to the required folder inside the public or private folder.

   > **Note**
   >
   > The private folder is displayed only if it exists for the user.
3. Select the required document and click on the **Properties** button.

   The Properties window for the document is displayed.
4. To edit the classification information maintained for the document:

   - In the Properties window, click on the **Document Additional Data** tab and click
     **Edit**.
   - Maintain the classification information and click **Save**.
5. To assign a class for the document:

   - In the Properties window, click on the **Miscellaneous** tab and click on the link provided to navigate to the DMS application.

     > **Note**
     >
     > The link to the DMS application in the Properties window can be the `Manage Documents` SAP Fiori application or the Change
     > Document screen in SAP GUI or PLM Web UI application.
   - Make the required changes and click **Save**.

## Result

You have maintained the classification
information for your document. The document is updated accordingly in SAP
S/4HANA.
