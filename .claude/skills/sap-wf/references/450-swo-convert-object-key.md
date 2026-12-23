# SWO_CONVERT_OBJECT_KEY
Source: https://help.sap.com/docs/ABAP_PLATFORM_NEW/a602ff71a47c441bb3000504ec938fea/e5191122f6f644d79acc0ca75a4a1e8c.html?locale=en-US&version=202510.001

## Syntax

```
FUNCTION SWO_CONVERT_OBJECT_KEY
  IMPORTING
    VALUE(I_OBJECT_TYPE) TYPE SWO_OBJTYP
    VALUE(I_KEY) TYPE SWO_TYPEID
    VALUE(I_SET_CURRENT_VERSION) TYPE FLAG
  EXPORTING
    VALUE(E_EFFECTIVE_KEY) TYPE SWO_TYPEID
    VALUE(E_MAX_SUPPORTED_KEY_VERSION) TYPE AS4VERS
  EXCEPTIONS
    INVALID_OBJECT_KEY.
```

## Parameters

| Parameter Name | Description |
| --- | --- |
| I\_OBJECT\_TYPE | Technical identifier of the object type |
| I\_KEY | Object key. Semantics depend on `I_SET_CURRENT_VERSION` parameter |
| I\_SET\_CURRENT\_VERSION | If set to ‘X’, the object key is expected to adhere to the current key version of the object type. The result in this case is a concatenation of `I_KEY` and the current version. Otherwise the key has to contain valid key information that will be adhered to. An empty version is interpreted as version 0000. The implementation of `IF_SWO_KEY_CONVERTER->CONVERT_KEY` is invoked in order to convert legacy keys into current keys. |
| E\_EFFECTIVE\_KEY | The corresponding current key |

## Exceptions

The `INVALID_OBJECT_KEY` exception occurs if the input key cannot be converted.
This happens if either the required key version exceeds the version number supported
in the system or if the `get_effective_key` method of the
corresponding converter class throws an exception. The `sy-msg`
variables are set to the corresponding error message.
