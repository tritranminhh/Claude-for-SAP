# Instantiation with Legacy Keys
Source: https://help.sap.com/docs/ABAP_PLATFORM_NEW/a602ff71a47c441bb3000504ec938fea/a80c82a61dab43b68573cd61ab083e78.html?locale=en-US&version=202510.001

## Macro SWC\_CREATE\_LEGACY\_OBJECT

### Syntax

```
swc_create_legacy_object <instance> <type> <key>
```

```
swc0_create_legacy_object <instance> <type> <key>
```

### Parameters

| Parameter Name | Description |
| --- | --- |
| instance | Variable of the `swc_object` / `swc0_object` type. The reference to the newly created instance will be returned in this variable. |
| type | Technical identifier of the object type |
| key | Object key containing valid key information. If the version of the key is empty, the key is treated as if it had version 0000. |

## Macro SWC\_CREATE\_REMOTE\_LEGACY\_OBJ

### Syntax

```
swc_create_remote_legacy_obj <instance> <type> <key> <logsys> <dialog>
```

```
swc0_create_remote_legacy_obj <instance> <type> <key> <logsys> <dialog>
```

### Parameters

| Parameter Name | Description |
| --- | --- |
| instance | Variable of the `swc_object` / `swc0_object` type. The reference to the newly created instance will be returned in this variable. |
| type | Technical identifier of the object type |
| key | Object key containing valid key information. If the version of the key is empty, the key is treated as if it had version 0000. |
| logsys | Identifier of a logical system |
| dialog | Boolean parameter indicating whether a dialog RFC connection should be used. |

## Macro SWC\_CREATE\_OBJECT\_FROM\_PERSISTENT

### Syntax

```
swc_object_from_persistent <reference> <instance>
```

```
swc0_object_from_persistent <reference> <instance>
```

### Parameters

| Parameter Name | Description |
| --- | --- |
| reference | Persistent object reference of type swotobjid |
| instance | Variable of the `swc_object` / `swc0_object` type. The reference to the newly created instance will be returned in this variable. |

### Remark

The key stored in the object reference is treated as a legacy key. The instance creation is
performed using the `swc_create_legacy_object` macro.
