# Instantiation with Explicit Keys
Source: https://help.sap.com/docs/ABAP_PLATFORM_NEW/a602ff71a47c441bb3000504ec938fea/39cc4a4ffe524c2183867da2ccc54118.html?locale=en-US&version=202510.001

## Macro SWC\_CREATE\_REMOTE\_OBJ\_W\_VERS

### Syntax

```
swc_create_remote_obj_w_vers <instance> <type> <key> <version> <logsys> <dialog>
```

```
swc0_create_remote_obj_w_vers <instance> <type> <key> <version> <logsys> <dialog>
```

### Parameters

| Parameter Name | Description |
| --- | --- |
| instance | Variable of the `swc_object` / `swc0_object` type. The reference to the newly created instance will be returned in this variable. |
| type | Technical identifier of the object type |
| key | Object key |
| version | Version of the object key |
| logsys | Identifier of a logical system |
| dialog | Boolean parameter indicating whether a dialog RFC connection should be used |
