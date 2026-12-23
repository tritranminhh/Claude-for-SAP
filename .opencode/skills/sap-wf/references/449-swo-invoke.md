# SWO_INVOKE
Source: https://help.sap.com/docs/ABAP_PLATFORM_NEW/a602ff71a47c441bb3000504ec938fea/1fdf6e17785647fe8de95a81d6698cce.html?locale=en-US&version=202510.001

## Syntax

```
FUNCTION SWO_INVOKE
  IMPORTING
    VALUE(ACCESS) LIKE SWOTP-ACCESS DEFAULT 'C'
    VALUE(OBJECT) LIKE SWOTRTIME-OBJECT
    VALUE(VERB) LIKE SWOTINVOKE-VERB DEFAULT SPACE
    VALUE(PERSISTENT) LIKE SWOTP-PERSISTENT DEFAULT SPACE
    VALUE(NORMALIZED_CONTIANER) TYPE SEU_BOOL DEFAULT 'X'
    VALUE(REQUESTER) LIKE SWOTOBJID DEFAULT SPACE
    VALUE(SYNCHRON) LIKE SWOTINVOKE-SYNCHRON DEFAULT '*'
    VALUE(UNSORTED_CONTAINER) LIKE SWOTINVOKE-SYNCHRON DEFAULT SPACE
    VALUE(NO_ARFC) TYPE SEU_BOOL DEFAULT SPACE
    VALUE(CONTAINER_VERSION) TYPE SWO_KEY_VERS DEFAULT '9997'
    VALUE(NORMALIZED_CONTAINER) TYPE SEU_BOOL DEFAULT 'X'
  EXPORTING
    VALUE(RETURN) LIKE SWOTRETURN
    VALUE(VERB) LIKE SWOTINVOKE-VERB
    VALUE(MODE_ID) LIKE SY-INDEX
  TABLES
    CONTAINER LIKE SWCONT.
```

## Parameters

| Parameter Name | Description |
| --- | --- |
| ACCESS | Call type. Possible values:   - G - Get an attribute value - P - Set an attribute value - C - Method call |
| OBJECT | Object reference, result of `SWO_CREATE` |
| VERB | Name of the attribute or method |
| PERSISTENT | Indicates that the container contains object keys rather than object references |
| NORMALIZED\_CONTAINER | The parameter is relevant if the container contains object references that are represented by key values. If the parameter is set to `'X'`, the runtime expects that each key value adheres to the current key version of the corresponding object type. Otherwise, the key value has to contain the respective version information. |
| SYNCHRON | Enforce synchronous method execution |
| UNSORTED\_CONTAINER | Indicates that the container content is not sorted in accordance with the `ELEMENT`, `TAB`, `INDEX` fields |
| NO\_ARFC | Enforce the usage of the new mode technique instead of asynchronous RFCs for asynchronous method execution. |
| CONTAINER\_VERSION | Specify the version of the container content if it is not identical to the version of the key that was used for instantiation. |
| RETURN | Return code |
| VERB | Name of the verb (method, attribute, or event) that was accessed |
| MODE\_ID | Identifier of the newly created mode. This value is defined only in the case of asynchronous method execution, and only if `NO_ARFC = X`. |
