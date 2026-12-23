# Adapting the Program Coding
Source: https://help.sap.com/docs/ABAP_PLATFORM_NEW/a602ff71a47c441bb3000504ec938fea/46e9d0b66a274b14a57a3c67f34d75c5.html?locale=en-US&version=202510.001

After you have changed the key into a GUID, it will now be necessary to access the
logical key instead of the object key.

## Context

This is achieved by introducing a private attribute that contains the logical key. The
`<OBJECT>` include contains the `swc_key`
and `swc_access_key` macros for this purpose.

The `swc_key` macro declares the `OBJECT-PRIVATE-KEY` variable,
which contains the logical key.

## Procedure

1. Remove the comments of the `begin of private` statement.

   The only parameter of `swc_key` is the name of the structure
   that describes the logical key.

   > **Note**
   >
   > At the beginning of the program, you will find a section for the private attributes. This
   > section needs to be edited as follows:

   > **Note**
   >
   > **Sample Code**
   > ```
   > data:
   > begin of private.
   > "   to declare private attributes remove comments and
   > "   insert private attributes here...
   > swc_key zmaterial_key.
   > data:
   > end of private,
   > ```
2. Invoke the `swc_access_key` macro to ensure that the logical key is
   initialized.

   You will also need to handle the exception that occurs if the logical key cannot be
   computed.

   > **Note**
   >
   > **Sample Code**
   > ```
   > try.
   > swc_access_key.
   > catch cx_swo_runtime_error into data(ex).
   > exit_with_runtime_exception ex.
   > endtry.
   > select single * from zmaterials into wa where
   > matnr = object-private-key-material and
   > bwkey = object-private-key-valuationarea and
   > bwtar = object-private-key-valuationtype.
   > ```

## Results

The program should now be free of syntax errors and can be used productively.
