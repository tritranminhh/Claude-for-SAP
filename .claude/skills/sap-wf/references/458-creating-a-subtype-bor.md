# Creating a Subtype (BOR)
Source: https://help.sap.com/docs/ABAP_PLATFORM_NEW/a602ff71a47c441bb3000504ec938fea/4f3c245754d72e4fe10000000a42189e.html?locale=en-US&version=202510.001

## Prerequisites

There is an object type in the system, which you want to extend
**without** modifying it directly.

> **Note**
>
> Creating a subtype and then editing it is the only way to extend an object type supplied by SAP.

## Procedure



1. Choose
   **Tools** → **Business Workflow** → **Development** → **Definition Tools** → **Business Object Builder**.

   This displays the screen
   **Business Object Builder: Initial Screen**.
2. Choose
   **Create**.

   The
   **Create Object Type** dialog box appears.
3. Maintain the fields
   **Object type**,
   **Object name**, Name and Description. When doing so, bear in mind the
   [general naming conventions for object types](354-general-naming-conventions-for-object-types-bor.md). In the field Supertype, enter the ID of the object type for which you want to create a subtype.
4. Specify a new program, which will include the implementation of the object type and assign the code letter of your application (usually Y or Z).
5. Choose
.

   The takes you to the screen
   **Change Object Type <object type>**: The new object type automatically inherits all the key fields, methods, attributes, and events defined for the supertype.
6. Add your own events, methods or attributes. These extensions must always begin with Y or Z. Edit the existing
   object type components if applicable.

   > **Note**
   >
   > The object type has to be generated after editing.
