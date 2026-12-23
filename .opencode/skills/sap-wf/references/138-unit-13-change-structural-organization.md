# Unit 13: Change Structural Organization
Source: https://help.sap.com/docs/ABAP_PLATFORM_NEW/a602ff71a47c441bb3000504ec938fea/4f30de4683c51618e10000000a42189b.html?locale=en-US&version=202510.001

## Use

In the tests you have carried out so far, you acted both as the requester and as the superior.

In this unit, you will change the organizational plan in such a way that the requester and superior are two different SAP users.

> **Note**
>
> You can change the organizational plan without modifying the workflow definition.

## Procedure

You enter a different user as the superior in the staff assignments of your organizational plan. Ask a colleague whether they would like to take part in this test. Or have yourself a second user created.

1. Choose **Tools** → **Business Workflow** → **Development** → **Definition Tools** → **Organizational Management** → **Organizational Plan** → **Change**.

   This takes you to the **Change Organization and Staffing (Workflow)** screen.
2. Search for your head of department position in the search area. The positions that were found are displayed in the selection area. Open yours by double-clicking on the entry in the change mode.

**Deleting position holders**

1. Select the row in the overview area in which the assignment to the user is entered.
2. Choose the arrow on the right next to the and then **Assignment**.

   The position of the department head is no longer occupied.

**Reassigning position holders**

1. Choose **User** in the search area and search for the user whom you want to assign to the position.

   All of the users that match the search criteria are displayed in the selection area.
2. Select the user whom you want to assign to the position and move them to the line **position: head of department (ini)** in the overview area using Drag&Drop.
3. Choose.

   This completes the changes to the staff assignments. The two positions are held by different persons.

## Result

You have changed the staff assignments by changing the assignment of users to a position. You can check this by displaying the staff assignments. To do so, proceed as described in [Unit 1: Define Organizational Structure](124-unit-1-define-organizational-structure.md).

You can also start with [Fourth Test](140-fourth-test.md) directly after this unit. The recipients of the work item for the step **Check notification of absence** are then determined from the possible agents for the single-step task. You have already assigned the position of department manager as possible processors to this task in [Unit 6: Task: Define "Check Notification of Absence”](130-unit-6-task-define-check-notification-of-absence.md).
