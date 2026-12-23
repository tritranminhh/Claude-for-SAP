# Extending the Length of Key Fields
Source: https://help.sap.com/docs/ABAP_PLATFORM_NEW/a602ff71a47c441bb3000504ec938fea/3fd6e2a61ccf451ab9c7dabedc6fe109.html?locale=en-US&version=202510.001

If the resulting key is not longer than 66 characters, you will have to extend the field
length.

## Procedure

1. Extend the length of the structure field that is used to define the object key.
2. Check if the new field length is compatible with the functionality that is used in the
   object program.

   The variable `OBJECT-KEY` reflects the new field length.
3. Check the coding that creates instances of the object using the `swc_create_object,
   swc_create_remote_object`, `swc0_create_object`, and
   `swc0_create_remote_object` macros.

   It must provide keys that adhere to the most recent key version in the current system.

## Results
