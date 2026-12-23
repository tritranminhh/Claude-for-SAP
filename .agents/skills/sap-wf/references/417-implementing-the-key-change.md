# Implementing the Key Change
Source: https://help.sap.com/docs/ABAP_PLATFORM_NEW/a602ff71a47c441bb3000504ec938fea/a303c7bbb0b0456ea96537d1a4e6232e.html?locale=en-US&version=202510.001

## Case 1

The key is not yet represented by a Globally Unique Identifier (GUID), and the length of the
key does not exceed 66 characters after the extension of the key field.

1. Extend the key field length.
2. Implement a mapper class, or just increase the version number. For more information, look
   here [Implementing a Mapping Class](421-implementing-a-mapping-class.md "To adapt business object (BO) types to the new key handling schema, you have to implement a corresponding mapping class. The mapping class has to implement the IF_SWO_KEY_CONVERTER interface.")

## Case 2

The key is not yet represented by a GUID, and the length of the key would exceed 66 characters
after the extension of the key field.

1. Convert the key into a GUID.
2. Implement a mapping class, or just increase the version number.
3. Adapt the relevant objects. For more information, look here [Introducing a Technical Key (GUID)](423-introducing-a-technical-key-guid.md "If the extended key is between 67 and 1000 characters, the key has to be replaced by a GUID. The corresponding key with the real values is referred to as the logical key. The GUID is mapped to the logical key using a database table.")

## Case 3

You already have a mapping class, and an ABAP Dictionary structure represents the current
logical key.

1. Create a copy of the structure, and extend the key field in the copied version.
2. Adapt the mapping class:

   1. Increase the type version.
   2. Extend the conversion methods so that they are able to handle all versions.
   3. Change the `GET_LOGICAL_KEY_STRUCTURE` method so that it returns the name
      of the correct structure (depending on the value of the `i_key_version` parameter).
