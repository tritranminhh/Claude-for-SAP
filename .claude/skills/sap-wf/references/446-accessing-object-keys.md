# Accessing Object Keys
Source: https://help.sap.com/docs/ABAP_PLATFORM_NEW/a602ff71a47c441bb3000504ec938fea/fa5e721d42214c33b64f7bb576f02424.html?locale=en-US&version=202510.001

## Macro SWC\_GET\_OBJECT\_KEY

### Syntax

```
swc_get_object_key <instance> <key>
```

```
swc0_get_object_key <instance> <key>
```

### Parameters

| Parameter Name | Description |
| --- | --- |
| instance | Variable of the `swc_object` / `swc0_object` type |
| key | The object key (current version) will be returned in this variable, but without the version information. If version mapping is defined for the corresponding object type, the last four characters are empty. |

### Remark

The key is not changed if the object type does not implement key versions.

## Macro SWC\_GET\_OBJECT\_KEY\_W\_VERSION

### Syntax

```
swc_get_object_key_w_version <instance> <key>
```

```
swc0_get_object_key_w_version <instance> <key>
```

### Parameters

| Parameter Name | Description |
| --- | --- |
| instance | Variable of `swc_object` / `swc0_object` type |
| key | The object key (current version) will be returned in this variable, including the version information. |

### Remark

This macro is useful if the key is persisted in order to be able to upgrade the key
on-the-fly, should the version increase in the future.
