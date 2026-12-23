# Creating and Editing SAP Organizational Object Assignments
Source: https://help.sap.com/docs/ABAP_PLATFORM_NEW/a602ff71a47c441bb3000504ec938fea/4eef52aa451757dde10000000a421bc1.html?locale=en-US&version=202510.001

## Use

So that you can define rules using organizational data, you must create and edit assignments between SAP Organizational
**Objects and Organizational Management** organizational objects.

> **Note**
>
> **Example**
> You want to restrict the task of
> **buying certain materials** to certain individuals within a specific organizational unit. This is achieved by creating an assignment between a purchasing group (purchasing groups are SAP Organizational Object Types ) and an organizational unit.

You can create assignments between any object classified as an
**SAP Organizational Object**, and the
**Organizational Management objects (organizational units, positions, jobs**, and
**work centers**). You apply a validity period to these assignments, so that changes in responsibility can be shown.

## Prerequisites

The SAP organizational object types must be defined in the Business Object Repository. For more information, see
[Editing the Basic Data of an Object Type](356-editing-the-basic-data-of-an-object-type-bor.md).

In Organizational Management Customizing you must specify which Organizational Management objects can be assigned to an organizational object type. For more information, see
[Organizational Management Administration](616-organizational-management-administration.md).

If you want to assign an organizational object type to an Organizational Management object that is not an organizational unit (for example, job or position), you must know an organizational unit in which it is used. Organizational Management objects to be assigned are always selected via an organizational unit.

## Procedure

> **Note**
>
> Assignments between
> **SAP organizational objects** and
> **objects from Organizational Management** can also be created in
> [Infotype 1208](https://help.sap.com/docs/ABAP_PLATFORM_NEW/a602ff71a47c441bb3000504ec938fea/4eebedd411324e70e10000000a42189d.html?locale=en-US&version=202510.001), or using the function module
> `RH_SAP_ORG_OBJEC_RELATE`.

**Creating Assignments**

1. From the SAP menu, choose
   **Tools** → **Business Workflow** → **Development** → **Definition Tools** → **Organizational Management** → **SAP Org. Objects** → **Create Assignments**.

   The
   **Initial Screen: Assignment to SAP Organizational Objects** screen appears.
2. Select the
   **Organizational unit** for which you want to create an assignment, or that contains the Organizational Management object for which you want to create an assignment. If necessary, choose a
   **Selection period**.
3. Choose one or more
   **SAP Organizational Object Types** for which you want to create an assignment. You have the following options:

   - **Organizational object type**

     You can only create assignments to objects with this one
     **SAP Organizational Object Type**. This reduces the number of steps you perform later, if creating assignments.
   - **All organizational object types**

     You can create assignments to objects with any
     **SAP Organizational Object Type**.
4. Choose
.

   The
   **Assignment to SAP Organizational Objects: Change** screen appears. The system displays the organizational unit and all the Organizational Management objects that are related to it.
5. Select the
   **Organizational Management object** you want to assign to an
   **SAP organizational object**.
6. Choose
   **.**
7. If you choose
   **All organizational object types** in step 3, the
   **Choose organizational object type** dialog box appears. Enter the organizational object type to which you want to create an assignment.
8. In the next dialog box, choose a specific object to which you want to create the assignment.

   The system creates an assignment between the two objects with unlimited validity.
9. If you want to put a time limit on the validity of the assignment, select the SAP organizational object and choose
. In the dialog box that appears, choose a delimitation date on which you want the assignment to become invalid, and then choose
   **Delimit**.

**Delete Assignment**

> **Caution**
>
> Only delete object assignments that were created incorrectly or by accident. To depict changed responsibilities, you must delimit the assignment, and create a new assignment.

1. Select the SAP organizational object whose assignment you want to delete.
2. Choose
   and confirm the confirmation prompt.
