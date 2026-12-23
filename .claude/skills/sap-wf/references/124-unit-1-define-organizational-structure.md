# Unit 1: Define Organizational Structure
Source: https://help.sap.com/docs/ABAP_PLATFORM_NEW/a602ff71a47c441bb3000504ec938fea/4f300ea083c51617e10000000a42189b.html?locale=en-US&version=202510.001

## Use

In order for the workflow system to establish the relationship between the requester and their superior, you must create an organizational plan in the system.

For this tutorial, of course, this organizational plan does not have to be complete and valid across the enterprise. To keep the test as simple as possible initially, define an organizational plan that only contains one administrator and one head of department.

Assign both items to yourself. As a result, all work items will appear in your own Business Workplace. Later you will modify the organizational plan such that you will have to work through the scenario with two users.

## Procedure

The organizational plan required for this tutorial consists, when complete, of **one** organizational unit (= "department"), which contains **two** positions: a head of department and an administrator.

Each position is described by one job and each position is assigned one user as holder. The head of department position is also designated as chief position of the organizational unit.

> **Note**
>
> Of course, a "real" organizational plan is created by arranging several organizational units with their positions in a hierarchy. Usually **several** positions are described by **one** job.
> For more information, see the documentation [Organizational Plan](https://help.sap.com/docs/ABAP_PLATFORM_NEW/a602ff71a47c441bb3000504ec938fea/4eef505c33915c3ee10000000a421bc1.html?locale=en-US&version=202510.001).

The procedure in this unit is divided into four parts:

1. You create an organizational unit.
2. Enter necessary jobs as required.
3. You create a position for the head of department in the new organizational unit.

   You define a position in three steps:

   1. You create a position that is assigned to your organizational unit.
   2. You assign a holder to the position.
   3. You assign a job to the position.
4. You create a position for the administrator in the organizational unit.

**Creating Organizational Units**

1. Choose **Tools** → **Business Workflow** → **Development** → **Definition Tools** → **Organizational Management** → **Organizational Plan** → **Create**.
2. Confirm the validity period proposed in the **Creating a Root Organizational Unit** dialog box.

   This takes you to the **Create Organization and Staffing (Workflow)** screen. This user interface is divided into four screen areas:

   ![diagram](images/124-unit-1-define-organizational-structure-img1.png)

   You can increase the size of the overview area by hiding the detail area. Choose or to display or hide the detail area.
3. On the **Basic Data** tab in the detail area, enter an abbreviation and a name in the **Organizational unit** input fields.

   - **Abbreviation**: < **ini**`_sales`>
   - **Name**: < `OrgUnit: Sales and Distribution (` **ini** `)`>
4. Choose.

   You can now create the position for a head of department and one administrator.

**Creating Jobs**

When enhancing an organizational unit, the necessary jobs are usually already available. For this tutorial however, you create the necessary jobs for head of department and administrator yourself.

1. Choose **Edit** → **Create Jobs**.

   The **Create jobs** dialog box is then displayed. The lower area contains a list of existing jobs and the upper area contains an input table in which you can create new jobs by entering abbreviations and names.
2. In the input table, enter an abbreviation and a name for each of the new jobs.

   Job - head of department:

   - **Object abbreviation**: < **ini**`_aleit_C`>
   - **Name**: < `Job: Administrator (`**ini**`)`>

   Job administrator:

   - **Object abbreviation**: < **ini**`_sach_C`>
   - **Name**: < `Job: Administrator (`**ini**`)`>
3. Choose.

**Creating a position for head of department**

1. Change to the overview area in the staff assignments of the organizational unit, in order to assign positions, jobs, and holders. Choose the arrow on the right next to the and then **Staff Assignments (list)**.
2. Choose.

   A new position is then created in the staff assignments and is displayed in a new line in the table. The position is vacant and no job is assigned to it.

On the **Basic Data** tab in the detail area, enter an abbreviation and a name in the **Position** input fields. Overwrite the previous contents.

- **Abbreviation**: < **ini**`_aleit_S`>
- **Description**: < `position: head of department (`**ini**`)`>

Assigning a holder to the position

You now assign SAP users to the positions. The staff assignments for your organizational unit are displayed and you see the vacant position in the table.

1. Select **User** in the search area and enter the search criteria in order to find your user names.

   All of the user names that match your search criterion are listed in the selection screen.
2. Select your user name in the selection area and drag it to the **Person**/**User** column of the position in the overview area.

   Confirm the message that the relationship period of the validity has been changed.
3. Set the **Head of own organizational unit** indicator in the detail area.

Assigning a job to the position

Assign the job of the head of department you created earlier to the position.

1. Select **Job** in the search area and enter the search criteria in order to find the job of the head of department.

   All jobs that match your search criterion are listed in the selection area.
2. Select `Stelle: Abteilungsleiter (`**ini**`)` in the selection area and drag it to the **Job** column of the position in the overview area.
3. Choose.

   The job is assigned to the position.

**Creating a position for administrator and assigning a holder and job**

You are now in the staff assignments of the organizational unit.

1. Choose.

   A new position is then created in the staff assignments and is displayed in a new line in the table. The position is vacant and no job is assigned to it.
2. On the **Basic Data** tab in the detail area, enter an abbreviation and a name in the **Position** input fields. Overwrite the previous contents.

   - **Abbreviation**: < **ini**`_sach_S`>
   - **Description**: < `Position: Administrator (`**ini**`)`>
3. Choose.
4. Select **User** in the search area and enter the search criteria in order to find your user names.
5. Select your user name in the selection area and drag it to the **Person/User** column of the position in the overview area.

   Confirm the message that the relationship period of the validity has been changed.
6. Select **Job** in the search area and enter the search criteria in order to find the job of administrator.
7. Select `Stelle: Sachbearbeiter (`**ini**`)` in the selection area and drag it to the **Job** column of the position in the overview area.
8. Choose.

## Result

Display your entire staffing schedule again and make sure that all the information listed is correct.

You can display a detailed view of jobs, users, and positions. Choose the relevant cell in the table by double-clicking it.

In the detail view of a position or job, all of the assigned tasks are displayed on the **Tasks** tab.

You have now completed the first unit (defining the organizational plan). You can now start on the next unit. To exit processing of the organizational plan, choose **Back**.
