# SWO_GET_OBJECT_KEYS
Source: https://help.sap.com/docs/ABAP_PLATFORM_NEW/a602ff71a47c441bb3000504ec938fea/0b306bdb64d14c9ab89d23105b50e88c.html?locale=en-US&version=202510.001

## Syntax

```
FUNCTION SWO_GET_OBJECT_KEYS
  IMPORTING
    VALUE(I_OBJECT_TYPE) TYPE SWO_OBJTYP
    VALUE(I_KEY) TYPE SWO_TYPEID
    VALUE(I_SET_CURRENT_VERSION) TYPE FLAG
  EXPORTING
    VALUE(E_OBJECT_KEYS) TYPE SWO_TYPEID_LIST
  EXCEPTIONS
    INVALID_OBJECT_KEY.
```

## Parameters

| Parameter Name | Description |
| --- | --- |
| I\_OBJECT\_TYPE | Technical identifier of the object type |
| I\_KEY | Object key. Semantics depend on the `I_SET_CURRENT_VERSION` parameter |
| I\_SET\_CURRENT\_VERSION | If set to ‘X’, the object key is expected to adhere to the current key version of the object type. The result in this case is a concatenation of `I_KEY` and the current version. Otherwise the key has to contain valid key information that will be adhered to. An empty version is interpreted as version 0000. The implementation of `IF_SWO_KEY_CONVERTER->CONVERT_KEY` is invoked in order to convert legacy keys into current keys. |
| E\_OBJECT\_KEYS | Vector of keys for all supported key versions |

## Exceptions

The `INVALID_OBJECT_KEY` exception occurs if vector cannot be computed.

## Remark

The vector is returned in a table of `SWO_TYPEID_LIST` type with line
`SWO_TYPEID` type.
