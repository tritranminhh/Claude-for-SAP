# SWO_OBJECT_ID_GET
Source: https://help.sap.com/docs/ABAP_PLATFORM_NEW/a602ff71a47c441bb3000504ec938fea/c8edb7f8550a42c6ae914afc5e2be327.html?locale=en-US&version=202510.001

## Syntax

```
FUNCTION SWO_OBJECT_ID_GET
  IMPORTING
    VALUE(OBJECT) LIKE SWOTRTIME-OBJECT
    VALUE(KEEP_OBJECT_VERSION_INFO) TYPE FLAG DEFAULT ABAP_FALSE
  EXPORTING
    VALUE(RETURN) LIKE SWOTRETURN
    VALUE(OBJID) LIKE SWOTOBJID.
```

## Remark

This function module is used to query the object key of an object instance. This key always
has the current version.

## Parameters

| Parameter Name | Description |
| --- | --- |
| OBJECT | Object instance (handle) |
| KEEP\_OBJECT\_VERSION\_INFO | - `ABAP_TRUE`: The key is not changed. - `ABAP_FALSE`: If the object type supports   key versioning, the last four characters are cleared.   The key is returned without the version information. |
| OBJID | Object key |
| RETURN | Return code |
