# Creating Objects
Source: https://help.sap.com/docs/ABAP_PLATFORM_NEW/a602ff71a47c441bb3000504ec938fea/4ef243ee7fec2f98e10000000a42189d.html?locale=en-US&version=202510.001

## Use

You depict the functional structure of your enterprise as an
[organizational plan](14-organizational-plan.md), by creating organizational objects (organizational units, positions etc.) in the
**overview area** and assigning them to objects that already exist.

## Prerequisites

To create a root organizational unit for a new organizational plan, you must be in
**Create mode** (
**Create Organization and Staffing** or
**Create Organization and Staffing (Workflow)**).

Create additional organizational objects

- in
  **Create mode**, if you are going to create additional objects straight away once you have created the root organizational object, without leaving the mode.
- in
  **Change mode** (
  **Change Organization and Staffing** or
  **Change Organization and Staffing (Workflow)**), if you have left create mode.

You are familiar with
[Validity](16-validity.md). Select a key date and preview period.

Which objects you can create depends on which display type is currently in the
**overview area**. Check which assignments can be depicted in a particular case by choosing
. If necessary, use
to switch to a display type in which you can carry out the required assignment.

For more information on the displays, see
[Displaying/Editing Objects](25-displaying-changing-objects.md).

## Procedure

**Creating Root Organizational Units**

You have chosen create mode.

1. In the
   **Create a root organizational unit** dialog box, enter the required validity period of the root organizational unit and confirm with
.

   The system creates a root organizational unit with the provisional name "New Organizational Unit".
2. In the detail area, replace the preset entries for object name and object description on the
   **Basic data** tab page with the name of your choice.
3. Save your entries by choosing
.

   You have created your root organizational unit.

**Creating Organizational Objects in the Structural Display**

1. In the overview area, select the object to which you want to assign the object being created.
2. Choose
.

   The
   **Choose Relationship** dialog box appears.
3. Select an object type.

   The system creates the object.
4. Over the tab pages in the
   **detail area**, edit the characteristics of the new object.

   For more information according to object type, see:

   - [Editing Organizational Units](https://help.sap.com/docs/ABAP_PLATFORM_NEW/a602ff71a47c441bb3000504ec938fea/4f1d64030d052695e10000000a42189e.html?locale=en-US&version=202510.001)
   - [Editing Positions](https://help.sap.com/docs/ABAP_PLATFORM_NEW/a602ff71a47c441bb3000504ec938fea/4f1eb10f7bd818c3e10000000a421937.html?locale=en-US&version=202510.001)
   - [Editing Jobs](https://help.sap.com/docs/ABAP_PLATFORM_NEW/a602ff71a47c441bb3000504ec938fea/4f1dc59d31f018c5e10000000a421937.html?locale=en-US&version=202510.001)
   - [Editing Tasks](https://help.sap.com/docs/ABAP_PLATFORM_NEW/a602ff71a47c441bb3000504ec938fea/4efd72e48cb12f9ae10000000a42189d.html?locale=en-US&version=202510.001)

**Creating Positions in Staff Assignments (List)**

1. Choose
.

   The system creates the new position.
2. Over the tab pages in the
   **detail area**, edit the characteristics of the new object.

   > **Note**
   >
   > You can also create new objects by copying. For more information, see
   > [Copying Objects](27-copying-objects.md).
   > You can always assign objects to other objects not just when you create them. For more information, see
   > [Assigning Objects](28-assigning-moving-repositioning-objects.md).
