# Logical Key Handling
Source: https://help.sap.com/docs/ABAP_PLATFORM_NEW/a602ff71a47c441bb3000504ec938fea/c99af985e39d4cd699ba388bfd483b31.html?locale=en-US&version=202510.001

## Macro swc\_key

### Syntax

```
swc_key <structure_name>
```

### Parameters

| Parameter Name | Description |
| --- | --- |
| structure\_name | Name of the ABAP Dictionary structure that represents the logical object key. Implementation of `IF_SWO_KEY_CONVERTER->GET_LOGICAL_KEY` is expected to return a result that has this type. |

### Remark

This macro declares two components:

- `key type <structure_name>` to access the logical key
- `key_computed type abap_bool` to indicate whether the logical key has
  already been computed

## Macro swc\_access\_key

### Syntax

```
swc_access_key
```

### Exceptions

This macro throws an exception of `cx_swo_runtime_error` type if the object
key cannot be converted into a logical key. It is therefore recommended that you
use this macro at the beginning of the method and leave it with an error
message.

> **Note**
>
> **Example**
> ```
> try.
> swc_access_key.
> catch cx_swo_runtime_error into data(ex).
> exit_with_runtime_exception ex.
> endtry.
> ```

### Remark

Every subroutine or method implementation that accesses the value of
`OBJECT-PRIVATE-KEY` must invoke this macro beforehand. The
`OBJECT-PRIVATE-KEY_COMPUTED` variable can be cleared in
order to enforce a recomputation of the logical key.
