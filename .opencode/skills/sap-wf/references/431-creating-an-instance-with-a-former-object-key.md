# Creating an Instance with a Former Object Key
Source: https://help.sap.com/docs/ABAP_PLATFORM_NEW/a602ff71a47c441bb3000504ec938fea/d97e1919dc6743d785b13450e6b7601e.html?locale=en-US&version=202510.001

If keys have been persisted in database tables, they may have a format that belongs to a
former object type version. There are special commands available to take this version
information into account.

## Context

You create an instance with a former object key that has already been persisted in database
tables. These persistent keys can have either no version at all or intermediate
versions. When instances are created using such keys, the version information has to
be taken into account by the BOR.

## Procedure

1. To indicate that a key contains valid version information, use one of the following
   macros:
   - You can include either `<CNTN01>`
     **or**
     `<CNTN02>` and
     `<CNTN03>`
   - Or simply use the `SWC0` macros from the`SWC0` type
     group.

   | <CNTN01>, <CNTN02> + <CNTN03> | <CNTN01\_SWC> |
   | --- | --- |
   | swc\_create\_legacy\_object | swc0\_create\_legacy\_object |
   | swc\_create\_remote\_legacy\_obj | swc0\_create\_remote\_legacy\_obj |
   | swc\_create\_from\_persistence | swc0\_create\_from\_persistence |

   > **Note**
   >
   > The two macros for remote instantiation have a fifth Boolean parameter for the selection of
   > a dialog RFC destination. If ‘X’ is passed, the system will opt to take
   > the RFC destination that was specified for dialog users in the
   > definition of the logical system.
   > The `test_material->time_travel( )` unit test method of
   > the `CL_KEY_CONV_MATERIAL` class demonstrates the use of
   > `swc0_create_object` and
   > `swo0_create_legacy_object`.
2. If the method invocation is performed directly using the `SWO_INVOKE`
   function module, set the`SET_CURRENT_KEY_VERSION` parameter to
   space.

   You do this to indicate that the version information of the key has to be
   considered.

## Results

An instance is created using the specified object key. If the creation process fails,
`SY-SUBRC` is set to 1. Otherwise the value is 0.
