# Monitoring of ABAP Workflows in Process Visibility
Source: https://learning.sap.com/courses/sap-workflow-overview-basics-strategy-and-extensibility/monitoring-of-abap-workflows-in-process-visibility

Unit: Understanding SAP Build Process Automation · 10 min

Objective: Monitor ABAP Workflows in Process Visibility

## Monitoring of ABAP Workflows in Process Visibility

### Process Visibility - an Overview

![Process Visibility as Part of SAP Build Process Automation](images/22-monitoring-of-abap-workflows-in-process-visibility-img1.png)

Process Visibility is a capability and part of SAP Build Process Automation to easily establish an end-to-end process monitoring.

![illustrates the Process visibility, a process monitoring tool for cloud, on-premise and hybrid environments.](images/22-monitoring-of-abap-workflows-in-process-visibility-img2.png)

Process visibility is a process monitoring tool for cloud, on-premise and hybrid environments.

![illustrated with Process visibility value you can achieve process excellence, transparency and transformation.](images/22-monitoring-of-abap-workflows-in-process-visibility-img3.png)

With process visibility you can achieve process excellence, transparency and transformation.

![Displays Process Visibility Capabilities](images/22-monitoring-of-abap-workflows-in-process-visibility-img4.png)

Main functionalities to support your business process monitoring are correlation, process status classification, configuration of process performance indicators and configuration of actions.

![Displays the Architecture of Process Visibility - Bigger Picture](images/22-monitoring-of-abap-workflows-in-process-visibility-img5.png)

In the architectural figure of SAP Process Visibility on BTP its dependencies to other services and systems are shown.

### Technical Integration of Business Workflows in Process Visibility - Overview

To add a Business Workflow in a Process Visibility Scenario for Workflow Monitoring purposes some technical integration work needs to be done (Example for SAP S/4HANA on-premise) beforehand.

The following steps need to be processed:

![Availability of the integration for SAP ERP, S/4 HANA (Cloud and OP)](images/22-monitoring-of-abap-workflows-in-process-visibility-img6.png)

1. Activate services, run setup, get users and authorizations in your subaccount and S/4HANA System.

![shows the SAP BTP Cockpit in a Trial Account](images/22-monitoring-of-abap-workflows-in-process-visibility-img7.png)

2. Set up a Cloud Connector between the subaccount and the SAP S/4HANA systems.

![shows the Cloud Connector Administration](images/22-monitoring-of-abap-workflows-in-process-visibility-img8.png)

3. Get the service keys and endpoints from Process Visibility Capability.

![Shows the Service Keys PVS](images/22-monitoring-of-abap-workflows-in-process-visibility-img9.png)

4. Export & Import certificates from Process Visibility Capability in SAP S/4HANA. For Export use URL: <https://bpmpvruntime.cfapps.sap.hana.ondemand.com/pv-service/rest/health>. Right click and go to *Certificate*.

![Shows the Export Certificate for PVS](images/22-monitoring-of-abap-workflows-in-process-visibility-img10.png)

5. Import in S/4HANA with Transaction: `STRUST`.

6. Create and configure integration in SAP S/4HANA Implementation Guide. Path: *ABAP Platform*→*Application Server*→*Business Management*→*SAP Business Technology Platform Integration*.

![Configuration in SIMGH](images/22-monitoring-of-abap-workflows-in-process-visibility-img11.png)

This path is subject to change. Check our documentation in S/4HANA 2021.

7. Maintain the destination to SAP S/4HANA system in SAP BTP and add additional Properties (use the user from step 5).

![Screenshot of Destination Configuration in SAP BTP](images/22-monitoring-of-abap-workflows-in-process-visibility-img12.png)

### Defining a visibility scenario with a Business Workflow and test the integration

After the technical integration is setup it is possible to create a process visibility scenario and add a SAP Business Workflow as process participant to achieve end-to-end process visibility on hybrid or local workflows.

Discover business workflow definitions to get the relevant process steps, events and context information.

![Screenshot of Visibility Scenario Configuration](images/22-monitoring-of-abap-workflows-in-process-visibility-img13.png)![Screenshot of Activate Visibility Scenario](images/22-monitoring-of-abap-workflows-in-process-visibility-img14.png)

Activate the scenario.

![Screenshot of Create Absence in S/4](images/22-monitoring-of-abap-workflows-in-process-visibility-img15.png)

After that you can start a process and Monitor the Scenario.

![Screenshot of Monitor PV Scenario](images/22-monitoring-of-abap-workflows-in-process-visibility-img16.png)

Check your workflow monitoring dashboard of your process visibility scenario.

![Screenshot of Process Dashboard](images/22-monitoring-of-abap-workflows-in-process-visibility-img17.png)

From the Dashboard you can easily drill down to an Business Object instance.

![Screenshot of an instance of the absence workflow.](images/22-monitoring-of-abap-workflows-in-process-visibility-img18.png)

The screenshot shows an instance of the absence workflow.
