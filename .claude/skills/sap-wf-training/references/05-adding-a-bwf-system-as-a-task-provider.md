# Adding a BWF System as a Task Provider
Source: https://learning.sap.com/courses/sap-workflow-overview-basics-strategy-and-extensibility/adding-a-bwf-system-as-a-task-provider

Unit: Setting Up and Configuring My Inbox App · 10 min

Objective: Add a BWF System as a task provider in an embedded system

## A BWF System as a Task Provider in a Hub Deployment

### To Add a BWF System as a Task Provider

1. Define trust between Gateway and the SAP system.
2. Create an RFC destination to connect to the SAP system. If there is already an RFC connection, proceed with step 3. To create the RFC destination, perform the following steps 2a until 2h:

   1. Log on to the Gateway system.

      > **Note**
      >
      > User credentials are required.
   2. Run transaction `SPRO`.
   3. Navigate to *SAP Reference IMG*→*ABAP Platform*→*SAP Gateway*→*OData Channel*→*Configuration*→*Connection Settings*→*SAP Gateway to SAP System*→*Manage RFC Destinations*.

      ![Screenshot of the navigation to SAP Reference IMG.](images/05-adding-a-bwf-system-as-a-task-provider-img1.png)
   4. Choose *Create*.

      ![screenshot of configuration of RFC COnnections](images/05-adding-a-bwf-system-as-a-task-provider-img2.png)
   5. Enter the following details:

      #### Details for an RFC Connection

      | Field | Description |
      | --- | --- |
      | RFC Destination | Enter a unique ID for the RFC destination |
      | Connection Type | 3 (ABAP connection) |
      | Description 1 | RFC destination for SAP system |

      ![The screenshot of Entering Details for an RFC Connection.](images/05-adding-a-bwf-system-as-a-task-provider-img3.png)
   6. Select *Load Balancing* to **`yes`** and provide the following details.

      #### Load Balancing Details

      | Field | Description |
      | --- | --- |
      | Target System | SID |
      | Msg. Server | server name of the system |
      | Enter the group of the system |  |
   7. On the *Logon & Security* tab, enter the *SAP system's client number*, activate *Current User*, and for *Trust Relationship* choose **`Yes`**.

      > **Note**
      >
      > Ensure that the trusted relationship for the system is created already.
   8. Save your settings and test the connection.

      ![The screenshot of Testing the Connection.](images/05-adding-a-bwf-system-as-a-task-provider-img4.png)
3. Configure SSO using assertion tickets.
4. Create an SAP system alias to be used by the Taskprocessing service. To create the SAP system alias:

   1. Navigate to *SAP Reference IMG*→*ABAP Platform*→*SAP Gateway*→*OData Channel*→*Configuration*→*Connection Settings*→*SAP Gateway to SAP System*→*Manage SAP System Aliases*.

      ![The IMG Activity: Manage SAP System Aliases](images/05-adding-a-bwf-system-as-a-task-provider-img5.png)
   2. Choose *New Entries*. Enter the following details for the system alias and then save your settings.

      ![The figure shows the screenshot of Choosing New Entries in the System Aliases.](images/05-adding-a-bwf-system-as-a-task-provider-img6.png)

      #### Details for the System Alias

      | Field | Description |
      | --- | --- |
      | SAP System Alias | Unique Name of the system alias |
      | Description | Descriptive text for the system alias |
      | For Local App | Check the box |
      | RFC Destination | Specify the RFC destination defined for your SAP system |
      | Software Version | For BWF: /IWPGW/BWF |

      ![The figure shows the screenshot of Entering the Details for the System Alias.](images/05-adding-a-bwf-system-as-a-task-provider-img7.png)
   3. Save.
5. Assign the SAP system alias to the Taskprocessing OData service. To do so:

   1. Navigate to *SAP Reference IMG*→*ABAP Platform*→*SAP Gateway*→*OData Channel*→*Administration*→*General Settings*→*Activate and Maintain Services*.

      ![The screenshot of The IMG Activity: Activate and Maintain Services.](images/05-adding-a-bwf-system-as-a-task-provider-img8.png)
   2. Click on the *Filter* icon and filter for *External Service Name*: **`Taskprocessing`**.

      ![The screenshot of Searching the Taskprocessing Service](images/05-adding-a-bwf-system-as-a-task-provider-img9.png)
   3. Double-click `Task gateway Service Version 2.0`. You can see the system aliases added to this service.

      ![The screenshot of Activating the Service](images/05-adding-a-bwf-system-as-a-task-provider-img10.png)
   4. To add a new system alias, select *Add System Alias*.

      ![The screenshot of Adding system alias to service](images/05-adding-a-bwf-system-as-a-task-provider-img11.png)
   5. Click on *New Entries*. In the *SAP System Alias* field, provide the ID of the system alias that you want to add and press *Enter*.
   6. Save.

### Add a BWF system as a task provider in a embedded System

Do the same configuration steps on your system and add a local RFC and System Alias.

![The screenshot of local system alias for embedded landscape](images/05-adding-a-bwf-system-as-a-task-provider-img12.png)![The screenshot of active service with added local system alias](images/05-adding-a-bwf-system-as-a-task-provider-img13.png)
