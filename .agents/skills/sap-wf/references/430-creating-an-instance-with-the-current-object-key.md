# Creating an Instance with the Current Object Key
Source: https://help.sap.com/docs/ABAP_PLATFORM_NEW/a602ff71a47c441bb3000504ec938fea/16ac4e7eba6b4f3fa424a9b98f88d435.html?locale=en-US&version=202510.001

The standard creation methods are used to create object instances with a key that has
the current version.

## Context

You want to instantiate an object using a key that adheres to the key version.

## Procedure

Use one of the following macros in your application code:

- You can include either `<CNTN01>`
  **or**
  `<CNTN02>` and `<CNTN03>`
  or `<CNTN01_SWC>`
- Or simply use the `SWC0` macros from the`SWC0` type group.

| <CNTN01>, <CNTN02> + <CNTN03> | <CNTN01\_SWC> |
| --- | --- |
| swc\_create\_object | swc0\_create\_object |
| swc\_create\_object\_from\_key | swc0\_create\_object\_from\_key |
| swc\_create\_remote\_object | swc0\_create\_remote\_object |
| swc\_create\_remote\_dialg\_object | swc0\_create\_remote\_dialg\_obj |
| swc\_create\_remote\_obj\_from\_key | swc0\_create\_rem\_obj\_from\_key |

> **Note**
>
> In all cases, the object key does not have to contain the version even though, by
> definition, these macros have the full 70 characters object key as input
> parameter.

## Results

The Business Object Repository (BOR) will replace the last 4 digits with the current version
number in the calling system unless it is initial. The last four positions are not
changed if no versioning is defined for the object type. The resulting key is used
to instantiate the object. If the creation process fails, `SY-SUBRC`
is set to 1. Otherwise the value is 0.
