# Specifying the Key Version Explicitly
Source: https://help.sap.com/docs/ABAP_PLATFORM_NEW/a602ff71a47c441bb3000504ec938fea/ed91509d7d6a4bc2aa3246d61ff6b9ef.html?locale=en-US&version=202510.001

There are special commands that can be used if the version information is not contained
in the object key, but you still want to provide this information.

## Context

You specify the key version explicitly if the version is known but is not an intrinsic part of
the object key.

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
| swc\_create\_remote\_obj\_w\_vers | swc0\_create\_remote\_obj\_w\_vers |

> **Note**
>
> When using the `swc_create_remote_obj_from_key` or
> `swc0_create_rem_obj_from_key` macros, it is also
> mandatory to specify the object type version for which the logical key
> is valid.
> In a case where the `SWO_INVOKE` function module is used for instance
> creation, the `SET_KEY_VERSION` parameter can be set to
> the version of the object key.

## Results

The object key is converted into the version that is supported in the system where the
instance is created. The resulting key is used for instantiation. If the creation
process fails, `SY-SUBRC` is set to 1. Otherwise, the value is 0.
