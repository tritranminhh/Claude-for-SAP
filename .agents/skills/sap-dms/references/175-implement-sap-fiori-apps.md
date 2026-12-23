# Implement SAP Fiori Apps
Source: https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/1317b7d3a93c4763a041b49532666fd7/8bc12306fb18453ab83d6d8ee75c925d.html?locale=en-US&version=2025.001

Implement SAP Fiori apps: Activate and test OData services, activate ICF services,
maintain business catalogs and groups.

## Prerequisites

- You are familiar with the `SAP S/4HANA` UI
  technologies as described in [SAP Fiori Overview](https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/1317b7d3a93c4763a041b49532666fd7/22bbe89ef68b4d0e98d05f0d56a7f6c8.html?locale=en-US&version=2025.001).
- You have set up your SAP Fiori system landscape as described in [Visualize Document Info Record](173-visualize-document-info-record.md "This app allows users with the Bill of Material (BOM) Engineer role to show 3D representations of specific product configurations based on a document info record (DIR). You can display DIR visualizations generated using the Visual Enterprise Generator or the Visualization SaaS application, and you can highlight corresponding parts in the visualization by selecting components in the Scene Tree table or directly in the 3D image."), including the
  installation of the SAP Fiori front-end server as an embedded or hub
  deployment.
- You have configured your SAP Fiori infrastructure as described in [SAP Fiori Overview](https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/1317b7d3a93c4763a041b49532666fd7/22bbe89ef68b4d0e98d05f0d56a7f6c8.html?locale=en-US&version=2025.001) and you can log on to the
  SAP Fiori launchpad.
- The ICF service `/sap/bc/lrep` is
  active (see also [0002467759](https://me.sap.com/notes/0002467759) ).
- The role **SAP\_BR\_BOM\_ENGINEER** is assigned to
  you.

## Activities

The end-to-end process of activating SAP Fiori is outlined in the `SAP S/4HANA` documentation
[Implement SAP Fiori Apps](https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/1317b7d3a93c4763a041b49532666fd7/22bbe89ef68b4d0e98d05f0d56a7f6c8.html?locale=en-US&version=2025.001).

Go to the SAP Fiori apps reference library at [SAP Fiori Apps](https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/1317b7d3a93c4763a041b49532666fd7/f42cbf488a3c4f18a570b20c57b77cfa.html?locale=en-US&version=2025.001). Open the tool and search for the app by
entering the Fiori ID in the search field): Visualize Document Info Record - Fiori
ID: **F7803**

The following steps give you an overview of the required implementation steps:

### Activate the OData Service

To activate the OData service, use the transaction **Activate and Maintain
Services** /IWFND/V4\_ADMIN (for version 4). (For more information,
see the chapter [Service Group Publishing](https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/1317b7d3a93c4763a041b49532666fd7/68bf513362174d54b58cddec28794093.html?locale=en-US&version=2025.001) in the `SAP S/4HANA`
documentation.

To activate the specific OData services on the front-end server, enter the technical name of
the OData service for your app (as maintained in the SAP Fiori apps reference
library) in the **External Service Name** field:

- UI\_DOCUMENT\_VISUALIZATION for Visualize Document Info Record

On the **Activate and Maintain Services** screen (in application
/IWFND/V4\_ADMIN), check if the system alias is maintained correctly. If not,
delete the alias and add the correct one.

**Testing OData Services**

You can test the OData services of the app by following these steps:

1. In the tree view in transaction /IWFND/V4\_ADMIN, expand **Service Groups** → **Your Service Group** → **the respective System Alias**. Double-click **Available
   Services**.
2. Select your service and choose **Service
   Test**.
3. Select **Continue** in **Test a Service
   via Gateway Client**.
4. The SAP Gateway Client opens. You can check the meta-data of your
   published service here.

### Activate ICF Services

To activate the Internet Communication Framework (ICF) services on your front-end
server, use transaction SICF to activate them. Follow the instructions on [Activate ICF Services of WebClient UI
Apps](https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/1317b7d3a93c4763a041b49532666fd7/22bbe89ef68b4d0e98d05f0d56a7f6c8.html?locale=en-US&version=2025.001).

Under **Filter Details**, enter the ICF service you want to activate:

- `path/sap/bc/ui5_ui5/sap/plm_visdir_s1` for Visualize
  Document Info Record

### Maintain Business Catalogs and Business Groups

You can use the business role (PFCG role), business group, and business catalog listed in the
app documentation provided for your apps in the [SAP Fiori apps reference library](https://fioriappslibrary.hana.ondemand.com/sap/fix/externalViewer/). See also the
`SAP S/4HANA`
documentation [Maintaining Business Catalogs and Business
Groups](https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/1317b7d3a93c4763a041b49532666fd7/22bbe89ef68b4d0e98d05f0d56a7f6c8.html?locale=en-US&version=2025.001).
