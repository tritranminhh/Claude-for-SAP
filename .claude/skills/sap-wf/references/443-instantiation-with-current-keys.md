# Instantiation with Current Keys
Source: https://help.sap.com/docs/ABAP_PLATFORM_NEW/a602ff71a47c441bb3000504ec938fea/8055771a3af147af855d439a2fc499ba.html?locale=en-US&version=202510.001

## Macro SWC\_CREATE\_OBJECT

### Syntax

```
swc_create_object <instance> <type> <key>
```

```
swc0_create_object <instance> <type> <key>
```

### Parameters

| Parameter Name | Description |
| --- | --- |
| instance | Variable of the `swc_object` / `swc0_object` type. The reference to the newly created instance will be returned in this variable. |
| type | Technical identifier of the object type |
| key | Object key that adheres to the current key version of the object type |

## Macro SWC\_CREATE\_REMOTE\_OBJECT

### Syntax

```
swc_create_remote_object <instance> <type> <key> <logical system>
```

```
swc0_create_remote_object <instance> <type> <key> <logical system>
```

### Parameters

| Parameter Name | Description |
| --- | --- |
| instance | Variable of the `swc_object` / `swc0_object` type. The reference to the newly created instance will be returned in this variable. |
| type | Technical identifier of the object type. |
| key | Object key that adheres to the current key version of the object type in the calling system. |
| logical system | Identifier of a logical system |

## Macro SWC\_CREATE\_REMOTE\_DIALG\_OBJECT

### Syntax

```
swc_create_remote_dialg_object <instance> <type> <key> <logical system>
```

```
swc0_create_remote_dialg_obj <instance> <type> <key> <logical system>
```

### Parameters

| Parameter Name | Description |
| --- | --- |
| instance | Variable of the `swc_object` / `swc0_object` type. The reference to the newly created instance will be returned in this variable. |
| type | Technical identifier of the object type |
| key | Object key that adheres to the current key version of the object type |
| logical system | Identifier of a logical system |

### Remark

Provided that a special destination for dialog users has been maintained for the specified
logical system, this destination will be used.

## Macro SWC\_CREATE\_OBJECT\_FROM\_KEY

### Syntax

```
swc_create_object_from_key <instance> <type> <key>
```

```
swc0_create_object_from_key <instance> <type> <key>
```

### Parameters

| Parameter Name | Description |
| --- | --- |
| instance | Variable of the `swc_object` / `swc0_object` type. The reference to the newly created instance will be returned in this variable. |
| type | Technical identifier of the object type |
| key | Logical key. The implementation of `IF_SWO_KEY_CONVERTER->GET_OBJECT_KEY` is expected to be able to compute a current object key for the specified logical key. |

## Macro SWC\_CREATE\_REMOTE\_OBJ\_FROM\_KEY

### Syntax

```
swc_create_remote_obj_from_key <instance> <type> <key> <version> <logsys> <dialog>
```

```
swc0_create_rem_obj_from_key <instance> <type> <key> <version> <logsys> <dialog>
```

### Parameters

| Parameter Name | Description |
| --- | --- |
| instance | Variable of the `swc_object` / `swc0_object` type. The reference to the newly created instance will be returned in this variable. |
| type. | Technical identifier of the object type |
| key | Logical key. The implementation of I`F_SWO_KEY_CONVERTER->GET_OBJECT_KEY` **in the remote system** is expected to be able to compute a current object key for the specified logical key. |
| version | Version of the object type for which the structure of the logical key has been defined |
| logsys | Identifier of a logical system |
| dialog | Boolean parameter indicating whether a dialog RFC connection should be used |
