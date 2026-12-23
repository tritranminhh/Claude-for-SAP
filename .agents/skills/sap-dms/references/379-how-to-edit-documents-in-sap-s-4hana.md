# How to Edit Documents in SAP S/4HANA
Source: https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/1317b7d3a93c4763a041b49532666fd7/138bbe1f4a5c461a8579593ccc46f33e.html?locale=en-US&version=2025.001

## Use

You can navigate to the DMS application in SAP `S/4HANA` and edit your documents. To do
this, as a prerequisite, the configuration settings for launchpad navigation must be maintained in the following path in SAP `S/4HANA`: **SAP Customizing Implementation Guide** → **Cross-Application Components** → **Document Management** → **Integration with SAP Document Center** → **Profile Settings for SAP Document Center**.

## Procedure

1. In the `Document Management Service, Application Option`, select a DMS file repository.

   The file repository is displayed with its respective folder information as maintained in SAP `S/4HANA`.
2. Navigate to the required folder inside the public or private folder.

   > **Note**
   >
   > The private folder is displayed only if it exists for the user.
3. Select the required document and click on the **Properties** button.

   The Properties window for the document is displayed.
4. In the Properties window, click on the **Miscellaneous** tab and click on the link provided to navigate to
   the DMS application.

   > **Note**
   >
   > The link to the DMS application in the Properties window can be the `Manage Documents` FIORI application
   > or the Change Document screen in SAP GUI or PLM Web UI application.

   The DMS application in SAP `S/4HANA` is displayed.
5. Edit the document as required and click **Save**.

   The document is updated in `Document Management Service, Application Option`.

## Result

You have navigated to the DMS application in SAP `S/4HANA` and edited your document. The document is updated accordingly in
`Document Management Service, Application Option`.
