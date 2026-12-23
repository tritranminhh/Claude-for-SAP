# SWO_GET_OBJECT_KEY
Source: https://help.sap.com/docs/ABAP_PLATFORM_NEW/a602ff71a47c441bb3000504ec938fea/0a0a8e7045f44ae78762b6c4b1347690.html?locale=en-US&version=202510.001

## Syntax

```
FUNCTION SWO_GET_OBJECT_KEY
  IMPORTING
    VALUE(I_OBJECT_TYPE) TYPE SWO_OBJTYP
    VALUE(I_LOGICAL_KEY) TYPE CHAR255
    VALUE(I_KEY_VERSION) TYPE AS4VERS
  EXPORTING
    VALUE(E_OBJECT_KEY) TYPE SWO_TYPEID
  EXCEPTIONS
    INVALID_OBJECT_KEY.
```

## Parameters

| Parameter Name | Description |
| --- | --- |
| I\_OBJECT\_TYPE | Technical identifier of the object type |
| I\_LOGICAL\_KEY | Logical key. The implementation of IF\_SWO\_KEY\_CONVERTER->GET\_OBJECT\_KEY is expected to be able to compute a current object key for the specified logical key. |
| I\_KEY\_VERSION | Version of the object type to which the structure of the logical key belongs. The parameter is passed to `IF_SWO_KEY_CONVERTER->GET_OBJECT_KEY`. |
| E\_OBJECT\_KEY | Current key with version information |

## Exceptions

The `INVALID_OBJECT_KEY` exception occurs if the logical key cannot be
converted into an object key. This happens if the `get_logical_key`
method of the corresponding converter class throws an exception. The
`sy-msg` variables are set to the corresponding error
message.
