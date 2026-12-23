# Defining Key Fields (BOR)
Source: https://help.sap.com/docs/ABAP_PLATFORM_NEW/a602ff71a47c441bb3000504ec938fea/4f3c12d6944e2b93e10000000a42189e.html?locale=en-US&version=202510.001

## Use

Use BOR objects are always identified using one or more
key fields. You specify what key information is required to uniquely identify an object of this type.

## Prerequisites

You are on the screen
**Change Object Type <object type>** in the
**Business Object Builder**.

## Procedure

1. Position the cursor on the component name
   **Key Fields** (blue background).

   > **Note**
   >
   > You cannot change the key fields in a
   > subtype.
2. Choose
.
3. Answer YES to the question
   **Create with ABAP Dictionary field proposals?**

   The
   **Create with Data Dictionary Field Proposals** dialog box appears.
4. Enter the table from which you want to reference the fields, and select the fields that are the key fields of your object type.

   > **Note**
   >
   > Only alphanumeric data types are allowed as key fields. The total length allowed for all key fields of an object type is 70 characters.
5. Edit the ID and texts of the key field as required. Bear in mind the
   [rules for naming object type components](355-rules-for-naming-object-type-components-bor.md).
6. Choose
.

For more information, see
[Data Declaration for Variables Used](409-data-declaration-for-variables-used-bor.md).
