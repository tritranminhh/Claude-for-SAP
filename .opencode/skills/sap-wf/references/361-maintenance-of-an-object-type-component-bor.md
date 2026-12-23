# Maintenance of an Object Type Component (BOR)
Source: https://help.sap.com/docs/ABAP_PLATFORM_NEW/a602ff71a47c441bb3000504ec938fea/4f3c1b2c54d72e4fe10000000a42189e.html?locale=en-US&version=202510.001

## Use

You use these functions to process individual
object type components.

## Prerequisites

You are on the screen
**Change Object Type <object type>** in the
**Business Object Builder**.

## Features

**Editing an object type component**

Position the cursor on an object type component and select
.

> **Note**
>
> If you position the cursor on the object type component name with a blue background, a tabular overview of all superordinate, defined object type components is displayed.

**Creating an object type component**

Position the cursor on the object type component name with a blue background and select
.

You can now process the newly-created object type component directly.

**Redefining an object type component**

Redefining an object type component inherited from the
supertype allows you to process it. Position the cursor on the object type component and select
. A redefined object type component loses its red background

> **Note**
>
> Key fields cannot be redefined.

**Deleting and renaming individual object type components**

Position the cursor on the object type component to be processed. To delete it, select
. To rename it, select
.

> **Note**
>
> You can only delete or rename object type components in the same SAP System release.

**Documentation for an object type component**

If you select the ID of an object type component and choose
, you can create documentation. You cannot create your own documentation for object type components of the kinds below. Instead, the documentation stored in the system is displayed.

| Kind of object type component | Documentation displayed |
| --- | --- |
| Method in which a BAPI is executed | BAPI documentation |
| Attribute that references a data element | Data element documentation |
| Key field that references a data element | Data element documentation |
