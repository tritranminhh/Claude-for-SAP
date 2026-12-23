# Installing and Setting Up the My Inbox App
Source: https://learning.sap.com/courses/sap-workflow-overview-basics-strategy-and-extensibility/installing-and-setting-up-the-my-inbox-app

Unit: Setting Up and Configuring My Inbox App · 25 min

Objective: Explain the installation and setup of the My Inbox app

## Installation and Setup of the My Inbox App

The *SAP Fiori My Inbox* app is a single go-to on premise Inbox for dealing with SAP and non-SAP workflows in an enterprise. It follows SAP Fiori design language for user experience.

With the *SAP Fiori My Inbox* app, you can:

1. Make decisions using mobile or desktop devices anywhere and anytime.
2. Process your standard and custom workflow tasks from multiple sources.
3. Collaborate in a mini forum for each task, share documents through tasks, and share tasks by e-mail and by explicit forwarding.
4. Execute tasks in mass.
5. Manage substitutes.

The *SAP Fiori My Inbox* app consists of a front-end component for the user interfaces, and a task gateway for OData services. You can use the app with any SAP or non-SAP back-end component that contains tasks/workflows. We deliver connectivity to SAP Business Workflow (SAP BWF) and SAP NetWeaver BPM; for others, custom task providers need to be built. The following architecture diagram provides an overview of My Inbox and its dependencies.

![Architecture View of My Inbox](images/03-installing-and-setting-up-the-my-inbox-app-img1.png)

Further details:

User experience
:   - All-new SAP Fiori UI.
    - Responsive across devices (desktop, tablet, mobile).

Benefits
:   - Aggregates into a single OData service based on standard Task Consumption model
    - Can be extended with additional providers via Task Gateway framework
    - Allows integration of tasks into external portal

Key Features
:   - Covers all relevant inbox use cases
    - Provides API to connect to non-SAP systems
    - Provides default connectors for SAP BPM, SAP BWF and SAP BTP Workflow Capability, Neo Environment

My inbox and **SAP Task Center**

The newer approval inbox as cloud service is **SAP Task Center** on **SAP BTP**. It is recommended as one workflow inbox, if you use SAP cloud solutions such as:

- SAP Fieldglass
- SAP SuccessFactors
- SAP S/4HANA Cloud
- SAP S/4HANA Cloud, Private Edition
- SAP S/4HANA On-premise
- SAP Concur
- SAP Ariba
- SAP Build Process Automation

![Overview of functionalities in SAP Task Center](images/03-installing-and-setting-up-the-my-inbox-app-img2.png)![Architecture of SAP Task Center](images/03-installing-and-setting-up-the-my-inbox-app-img3.png)


## Set Up and Configure My Inbox

Before you start to implement the app, ensure that your system landscape has been set up to enable SAP Fiori. This also implies that the front-end and back-end components for your app are already available in this system landscape.

You can find the required SAP Notes for the *My Inbox* app in the **Release Information Note for My Inbox 2106212**.

In the following lessons, we will learn how to go about achieving the above steps. We will also look into how to integrate back-end workflows from SAP BWF and SAP Business Process Management (SAP BPM) into My Inbox and available customizations for My Inbox, Task Gateway, and workflows.

Once installation is complete, you need to:

### Steps

1. Activate the Taskprocessing OData service (activation is done in transaction `/IWFND/MAINT_SERVICE`).
2. Activate the **`My Inbox`** SAPUI5 application in `SICF`.
3. Enable *My Inbox* app access in the SAP Fiori launchpad.


## Activate the Taskprocessing OData Service

To Activate the Taskprocessing OData Service:

### Steps

1. Log into the Gateway system.

   > **Note**
   >
   > User credentials are required here.
2. Run transaction *Activate* and maintain services (`/IWFND/MAINT_SERVICE`).

   ![The figure shows the screenshot of transaction Activate and Maintain Services with choosing Add Services option.](images/03-installing-and-setting-up-the-my-inbox-app-img4.png)
3. Choose *Add Service*.

   ![The figure shows the screenshot of Add selected services.](images/03-installing-and-setting-up-the-my-inbox-app-img5.png)
4. Enter the system alias of your back-end system.

   > **Note**
   >
   > You can choose *local* or any available system alias.
5. In the *External Service Name* field, enter **`TASKPROCESSING`**.
6. In the *Version* field, enter version **`2`**.
7. Choose *Get Services*.
8. Choose *Add Selected Services*.

   ![The figure shows the screenshot of Details of service.](images/03-installing-and-setting-up-the-my-inbox-app-img6.png)
9. Enter a technical name for the service in your customer namespace. For example: **`ZTASKPROCESSING`**.
10. Assign a package or choose *Local Object*.
11. Choose *Execute* to save the service.


## Activate the UI5 Service

To activate the My Inbox UI5 application:

### Steps

1. Log in to the front-end server.
2. On the front-end server, run transaction `SICF` (Maintain Services) and press *F8*.
3. Navigate to *default\_host*→*sap*→*bc*→*ui5\_ui5*→*sap*→*ca\_fiori\_inbox*.
4. To activate the service (*My Inbox SAPUI5* application), choose *Service/Host*→*Activate*.

   ![The figure shows the screenshot of My Inbox SAPUI5 with the Activate My Inbox service option.](images/03-installing-and-setting-up-the-my-inbox-app-img7.png)
