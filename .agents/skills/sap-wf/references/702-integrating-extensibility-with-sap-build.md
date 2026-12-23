# Integrating Extensibility with SAP Build
Source: https://help.sap.com/docs/ABAP_PLATFORM_NEW/a602ff71a47c441bb3000504ec938fea/eb4fd7ab783744dd908e58cdcff98e78.html?locale=en-US&version=202510.001

You can enable the communication between SAP S/4HANA and SAP Build.

This scenario allows to extend the SAP S/4HANA system with capabilities of SAP Build in the
Cloud Foundry environment. The extension is available in the user actions menu of the
SAP Fiori launchpad. For more information, see [User Menu](https://help.sap.com/docs/ABAP_PLATFORM_NEW/a602ff71a47c441bb3000504ec938fea/4fc8d03390c342da8a60f8ee387bca1a.html?locale=en-US&version=202510.001).

You set up the scenario by following the tasks:

1. To configure your ABAP system, choose **SAP Menu** → **Tools** → **Customizing** → **IMG** → **Execute Project**. Then, choose the **Display SAP Reference IMG**
   button. Alternatively, enter transaction code `SPRO`.
2. Choose **SAP Customizing Implementation Guide** → **ABAP Platform** → **Application Server** → **Business Management** → **SAP Business Technology Platform Integration** → **SAP Build Extensibility Integration**.
3. Execute the activities under SAP Build Extensibility Integration.

> **Note**
>
> If Create Extension is not available in
> the user menu, ensure that these additional prerequisites are met:
> - You are in an application on the SAP Fiori launchpad.
> - The application allows extensibility.
> - You use a desktop or a tablet.
