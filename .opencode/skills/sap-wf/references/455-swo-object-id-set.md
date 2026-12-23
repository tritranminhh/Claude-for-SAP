# SWO_OBJECT_ID_SET
Source: https://help.sap.com/docs/ABAP_PLATFORM_NEW/a602ff71a47c441bb3000504ec938fea/bb6c71da915b49e8ad72943ab8470573.html?locale=en-US&version=202510.001

## Syntax

```
FUNCTION SWO_OBJECT_ID_SET
  IMPORTING
    VALUE(OBJECT) LIKE SWOTRTIME-OBJECT
    VALUE(OBJECTKEY) LIKE SWOTRTIME-OBJKEY
    VALUE(REFRESH_OBJECT) LIKE SWOTENV-DB_FREE DEFAULT SPACE
    VALUE(SET_CURRENT_KEY_VERSION) TYPE FLAG DEFAULT 'X'
  EXPORTING
    VALUE(RETURN) LIKE SWOTRETURN.
```

## Remark

This function module is used to query the object key of an object instance. This key always
has the current version.

## Parameters

| Parameter Name | Description |
| --- | --- |
| OBJECT | Object instance (handle) |
| OBJECTKEY | Object key. Semantics depend on the `I_SET_CURRENT_VERSION` parameter. |
| REFRESH\_OBJECT | If set to 'X', the object instance will be refreshed. |
| SET\_CURRENT\_KEY\_VERSION | If set to ‘X’, the object key is expected to adhere to the current key version of the object type. Otherwise, the key has to contain valid key information that will be adhered to. An empty version is interpreted as version 0000. |
| RETURN | Return code |
