# Adding a SAP BPM System as a Task Provider
Source: https://learning.sap.com/courses/sap-workflow-overview-basics-strategy-and-extensibility/adding-a-sap-bpm-system-as-a-task-provider

Unit: Setting Up and Configuring My Inbox App · 10 min

Objective: Add a SAP BPM system as a task provider

## BPM System as a Task Provider

### To Add a SAP BPM System as a Task Provider:

1. Define trust between SAP Gateway and the AS Java system.
2. Create a Web service proxy port to connect to the SAP BPM System. To do so:

   1. Log on to the Gateway system.
   2. Run transaction `SOAMANAGER`.
   3. Navigate to *Service Administration*→*Web Service Configuration*. Search for *Consumer proxy***`TASK*`**.

      ![Finding the Consumer Proxy TASK*](images/06-adding-a-sap-bpm-system-as-a-task-provider-img1.png)
   4. Click on the resulting link: `/IWPGW/CO_BPM_TASK_FACADE`.

      ![Clicking the Result](images/06-adding-a-sap-bpm-system-as-a-task-provider-img2.png)
   5. Select *Create*→*Manual Configuration*, enter a *Logical Port Name*, and click *Next*.

      ![Entering Details](images/06-adding-a-sap-bpm-system-as-a-task-provider-img3.png)
   6. Select *SAP Authentication Assertion Ticket* and click *Next*.

      ![Details for the Consumer Security Step](images/06-adding-a-sap-bpm-system-as-a-task-provider-img4.png)
   7. Enter *URL Access path, Computer Name of Access URL, Port Number of Access URL*, and*URL Protocol Information* and click *Finish*.

      ![Performing HTTP Settings](images/06-adding-a-sap-bpm-system-as-a-task-provider-img5.png)
   8. Choose *Ping Web Service* to test the connection.

      ![Testing the Connection](images/06-adding-a-sap-bpm-system-as-a-task-provider-img6.png)
3. Create an SAP system alias to be used by the Taskprocessing service. To do so:

   1. Navigate to *SAP Reference IMG*→*ABAP Platform*→*SAP Gateway*→*OData Channel*→*Configuration*→*Connection Settings*→*SAP Gateway to SAP System*→*Manage SAP System Aliases*.

      ![Manage SAP System Aliases IMG Activity](images/06-adding-a-sap-bpm-system-as-a-task-provider-img7.png)
   2. Choose *New Entries*.

      ![Choosing New Entries for SAP System Aliases](images/06-adding-a-sap-bpm-system-as-a-task-provider-img8.png)
   3. Enter the following details for the system alias and then save your settings.

      #### Details for the System Alias

      | Field | Description |
      | --- | --- |
      | SAP System Alias | Unique Name of the system alias |
      | Description | Descriptive text for the system alias |
      | For local app | Check the box |
      | RFC Destination | None |
      | Software Version | For BPM: /IWPGW/BPM |
      | WS Provider System | Web Service proxy logical port name |

      ![Entering Details for SAP System Aliases](images/06-adding-a-sap-bpm-system-as-a-task-provider-img9.png)
   4. Save.
4. Assign *SAP System alias* to the *Taskprocessing OData Service* as per the previous description *To Add a BWF System as a Task Provider*.
