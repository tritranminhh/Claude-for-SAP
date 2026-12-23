# Introducing a Technical Key (GUID)
Source: https://help.sap.com/docs/ABAP_PLATFORM_NEW/a602ff71a47c441bb3000504ec938fea/e941ad1ba175463298e5f115efbe6756.html?locale=en-US&version=202510.001

If the extended key is between 67 and 1000 characters, the key has to be replaced by a
GUID. The corresponding key with the real values is referred to as the logical key. The GUID
is mapped to the logical key using a database table.

![Mapping a logical key to a technical key (GUID)](images/423-introducing-a-technical-key-guid-img1.png "Mapping a logical key to a technical key (GUID)")Mapping a logical key to a technical key (GUID)

The following sections describe the adaptations that will be necessary:

- [Defining the Logical Key as a Structure in the ABAP Dictionary](424-defining-the-logical-key-as-a-structure-in-the-abap-dictiona.md "You have to create a structure in the ABAP Dictionary that reflects the logical key of the business object (BO). The logical key is used to create object instances. Moreover, the logical key is available in the object program as a private attribute.") to be able to convert between logical
  and technical keys
- [Changing the Key of the Business Object Type](425-changing-the-key-of-the-business-object-type.md "You have to change the key of the business objects (BO) to reflect the key field of the mapping table, the Globally Unique Identifier (GUID).") to introduce a GUID
- [Adapting the Program Coding](426-adapting-the-program-coding.md "After you have changed the key into a GUID, it will now be necessary to access the logical key instead of the object key.") to work with the logical key
- [Extending the Mapping Class](427-extending-the-mapping-class.md "If technical keys are used, further methods of the mapping class have to be redefined.") to provide the mapping mechanism
- [Adapting Invocations](428-adapting-invocations.md "After such a radical change to the object key, existing coding where instances of the object type have to be created will no longer work. The reason for this is that they are not able to create the required Globally Unique Identifier (GUID) key.") to prepare the coding to use the
  logical key
