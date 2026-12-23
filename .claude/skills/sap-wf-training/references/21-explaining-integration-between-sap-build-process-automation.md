# Explaining Integration Between SAP Build Process Automation and S/4HANA / SAP ECC
Source: https://learning.sap.com/courses/sap-workflow-overview-basics-strategy-and-extensibility/explaining-integration-between-sap-build-process-automation-and-s-4hana-sap-ecc

Unit: Understanding SAP Build Process Automation · 10 min

Objective: Explain Integration Between SAP Build Prcoess Automation Workflow and S/4HANA / SAP ECC

## The Need for Hybrid Workflow Extensions

### Needs for workflow extensions are:

- Connect and orchestrate process **in hybrid landscapes**.
- Include **process participants from outside** who are not part of the core system.
- Enhance **local workflows** running in **SAP ERP** or **SAP S/4HANA with new technologies**, **new process innovations and accelerated extensions** with **Business Technology Platform (AI Services, Workflow Content, RPA bots)**.
- **Secure investments** in existing workflow implementations and combine with **new Cloud investments**.

Process Visibility is a capability and part of SAP Build Process Automation to easily establish an end-to-end process monitoring.

SAP Build Process Automation capabilities can be leveraged over the integration concept. The integration with SAP Build Process Automation is available for ABAP Platform (also known as SAP NetWeaver) 7.50 Support Package 35 and higher.

![Displays Workflow Extensions with SAP Build Process Automation](images/21-explaining-integration-between-sap-build-process-automation-img1.png)

There are several orchestration and centralization capabilities on BTP that can be leveraged also for S/4HANA.

![SAP Build Process Automation capabilities and integration](images/21-explaining-integration-between-sap-build-process-automation-img2.png)

Over the extension the Business Workflows can be enhanced with Capabilities on BTP SAP Build Process Automation.

![Extensions of SAP Business Workflow](images/21-explaining-integration-between-sap-build-process-automation-img3.png)

Extension Steps for SAP Business Workflow are available for SAP ECC and S/4HANA.

In-App extension step in Manage Workflows is only available for flexible workflow in S/4HANA not in SAP ECC

![In-App extension step in Manage Workflows](images/21-explaining-integration-between-sap-build-process-automation-img4.png)![Custom purchasing scenario with extension step](images/21-explaining-integration-between-sap-build-process-automation-img5.png)

A possible Business Scenario could be in Procurement.

The following technical integration steps need to be processed for configuration to extend a flexible workflow in S/4HANA OP.

![configuration overview for the integration scenario](images/21-explaining-integration-between-sap-build-process-automation-img6.png)![IMG configuration of the integration from S/4HANA OP to SAP Build Process Automation](images/21-explaining-integration-between-sap-build-process-automation-img7.png)

### S4HANA Cloud Edition

You can call the communication Scenario SAP BTP Workflow Integration (SAP\_COM\_0542 SAP [Workflow Service Integration](https://help.sap.com/viewer/65de2977205c403bbc107264b8eccf4b/Cloud/en-US/b7931f7b42d5433987b9d3f30e2445fd.html)) to start a SAP Build Process Automation workflow over the embedded Steampunk ABAP possibilities in every Custom Code.
