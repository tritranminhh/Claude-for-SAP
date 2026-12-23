# Implementing a Mapping Class
Source: https://help.sap.com/docs/ABAP_PLATFORM_NEW/a602ff71a47c441bb3000504ec938fea/7dc9f59588f64d31a12e74e6d550c45f.html?locale=en-US&version=202510.001

To adapt business object (BO) types to the new key handling schema, you have to
implement a corresponding mapping class. The mapping class has to implement the
`IF_SWO_KEY_CONVERTER` interface.

## Procedure

1. Implement a subclass of `CL_SWO_KEY_CONVERTER_ROOT`.

   Depending on whether you are using technical keys, so-called Globally Unique Identifiers
   (GUID), you can copy one of the
   `CL_SWO_TEMPLATE_KEY_CONV_GUID` or
   `CL_SWO_TEMPLATE_KEY_CONV` classes.
2. Redefine at least the following `CONVERT_KEY`, `DOWNGRADE_KEY`
   methods:

   > **Note**
   >
   > The other methods may have to be redefined if the default implementations do not fit your
   > needs. When redefining the methods, ensure that they adhere to the
   > detailed specification that can be found in the interface itself.

   | Method Name | Description |
   | --- | --- |
   | CONVERT\_KEY | This method takes as input parameters an object key (with max. 66 characters) as well as a key version. The result is the key value that adheres to the current key version. |
   | GET\_CURRENT\_KEY\_VERSION | This method returns the highest version number that is currently supported in the system.   > **Note** > > **Note** The default implementation returns the value '0001'. |
   | DOWNGRADE\_KEY | This method converts a key that adheres to the current version into an older version.  It is used in RFC scenarios where the object type is defined both on the calling and on the called side. If, in this case, the supported version on the called side is incompatible with the object key version on the calling side, this method is invoked in order to compute a key that can be consumed by the caller. |
   | GET\_KEY\_FIELD\_FROM\_PARAMETERS | This method computes the current value of a key field from BAPI parameters. It is relevant only if the business object type has methods that are flagged as API methods, and therefore serve as a wrapper for a BAPI. (See also [Special Handling for API Methods](434-special-handling-for-api-methods.md "BOR methods that are flagged as API methods are used for IDoc processing. The corresponding BAPIs are adapted to the extended field length by adding new parameters. In particular, if key fields or logical key fields are affected, it is required that you explicitly declare the new parameters that refer to the object key.")) |
3. Run transaction `SWO1`.

   The **Business Object Builder: Initial Screen** screen is
   opened.
4. In the Object/Interface Type input field, enter the name of the
   business object and choose Change.
5. In the toolbar, choose the Basic Data button.

   The **Object Type** screen is opened.
6. In the **General** tab, choose the Edit button next to the
   Key Converter input field.

   The **Change Key Converter** dialog is opened.
7. In the Key Converter input field, enter the name of the
   converter class.
8. Confirm the dialog.
9. Save the changes.
10. Choose the button from the toolbar to
    generate the object type.

## Results

The runtime can now process object keys with the supported key versions
correctly.
