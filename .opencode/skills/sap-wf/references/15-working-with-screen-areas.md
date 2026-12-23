# Working with Screen Areas
Source: https://help.sap.com/docs/ABAP_PLATFORM_NEW/a602ff71a47c441bb3000504ec938fea/4ef29d997fdc5f89e10000000a42189b.html?locale=en-US&version=202510.001

## Use

You use the user interface in the **Organization and Staffing** or **Organization and Staffing (Workflow)** view to create, display, and edit organizational plans.

The user interface is divided into various areas, each of it which fulfills specific functions.

![diagram](images/15-working-with-screen-areas-img1.png)

Together, the **search area** and the **selection area** make up the [Object Manager](21-object-manager.md).

In the search area you can choose between different **object types**. Depending on whether you are in the **Organization and Staffing** or **Organization and Staffing (Workflow)** view, you are offered different object types to choose from.

> **Note**
>
> Each time you access the **Organization and Staffing** or **Organization and Staffing (Workflow)** views, the objects that you edited last are automatically called up, though (if appropriate) with a new date. You can continue editing the objects directly. In addition, the last user-specific settings relating to the size of the screen, and in some cases the preview period, are available again.
> You can reset user-specific settings in the object manager using the report RH\_DELETE\_OM\_USER\_SETTINGS. For more information, see the report documentation.
> You can reset the last object selection and the preview period using the report RH\_DELETE\_NF\_USER\_SETTINGS. For more information, see the report documentation.
> Note that the reset takes place across all applications.

## Prerequisites

Before you work with screen areas in the **Organization and Staffing** or **Organization and Staffing (Workflow)** views, you must be familiar with [Validity](16-validity.md).

You have decided to use either the **Organization and Staffing** or the **Organization and Staffing (Workflow)** view. Select the required view by choosing **Goto** → **Change View**.

## Process

A typical work process could contain the following steps:

1. In the **Search Area**, [find](22-finding-selecting-objects.md) one or more objects that you want to display or edit, for example:

   - A complete organizational structure
   - All objects of a certain object type, positions, for example
   - One or more objects of a certain object type, for example, a particular organizational unit
2. The objects found are listed in the **Selection Area**. Select one of these objects as follows:

   - If you want to [display](25-displaying-changing-objects.md) the object itself, including its environment in the overview area and its characteristics in the detail area, double-click it.
   - If you want to [assign](28-assigning-moving-repositioning-objects.md) it to another object (a position to an organizational unit, for example) using drag and drop; click it.
3. In the **Overview Area**:

   - The selected object and its environment are displayed.

     The environment can be displayed as follows, depending on the object type:

     - **Organizational structure**
     - **Report hierarchy**
     - **Staff assignments** in the form of a list or a tree structure
     - **Task assignments**
     - **Organizational assignments**
     - **Job assignments**
     - **Task hierarchy**
     - **Agent**
     - **Account assignment**
   - You can do the following, if required:

     - Switch between these representations of the object’s environment using
     - [Create](26-creating-objects.md), [copy](27-copying-objects.md), [assign/move/reposition](28-assigning-moving-repositioning-objects.md), or [terminate/delete](29-terminating-deleting-objects-or-assignments.md) new objects
     - Select another object
4. In the **Detail Area**, characteristics of the selected object are [displayed](25-displaying-changing-objects.md) on tab pages. You can [edit](25-displaying-changing-objects.md) the characteristics of this object or add new ones, as required.

   Using, you can hide the detail area, so that you can enlarge the overview area. You can display the detail area again using.

   > **Note**
   >
   > In Customizing you can define which tab pages should be displayed. For more information, see the Implementation Guide (IMG) under **Personnel Management** → **Organizational Management** → **Hierarchy Framework**.
