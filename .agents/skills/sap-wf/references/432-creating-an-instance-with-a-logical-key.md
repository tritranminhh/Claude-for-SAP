# Creating an Instance with a Logical Key
Source: https://help.sap.com/docs/ABAP_PLATFORM_NEW/a602ff71a47c441bb3000504ec938fea/f4fca331057e4732a9e9fa4083ac79c1.html?locale=en-US&version=202510.001

New functions are provided that handle logical keys.

## Context

If technical keys are used, you must use Globally Unique Identifiers (GUID) for the object
instantiation. Since this can be inconvenient, it is also possible to specify the
logical key instead.

## Procedure

Use one of the following macros to specify the key version explicitly:

- You can include either `<CNTN01>`
  **or**
  `<CNTN02>` and
  `<CNTN03>`
- Or simply use the `SWC0` macros from the`SWC0` type
  group.

| <CNTN01>, <CNTN02> + <CNTN03> | <CNTN01\_ SWC> |
| --- | --- |
| swc\_create\_object\_from\_key | swc0\_create\_object\_from\_key |
| swc\_create\_remote\_obj\_from\_key | swc0\_create\_rem\_obj\_from\_key |

## Results

The macros take the logical key and convert it into a technical key. This key is used to
instantiate the object. If the creation process fails, `SY-SUBRC` is
set to 1. Otherwise the value is 0.
