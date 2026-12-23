# SWO_INVOKE_PERSISTENT
Source: https://help.sap.com/docs/ABAP_PLATFORM_NEW/a602ff71a47c441bb3000504ec938fea/8e9f9ca522da43ad87dcb1411b998aa0.html?locale=en-US&version=202510.001

## Syntax

```
FUNCTION SWO_INVOKE_PERSISTENT
  IMPORTING
    VALUE(ACCESS) LIKE SWOTP-ACCESS DEFAULT 'C'
    VALUE(OBJECT) LIKE SWOTOBJID
    VALUE(VERB) LIKE SWOTINVOKE-VERB DEFAULT SPACE
    VALUE(REQUESTER) LIKE SWOTOBJID DEFAULT SPACE
    VALUE(SYNCHRON) LIKE SWOTINVOKE-SYNCHRON DEFAULT '*'
    VALUE(UNSORTED_CONTAINER) LIKE SWOTINVOKE-SYNCHRON DEFAULT SPACE
    VALUE(SET_CURRENT_KEY_VERSION) TYPE FLAG DEFAULT 'X'
    VALUE(SET_KEY_VERSION) TYPE AS4VERS DEFAULT '9998'
    VALUE(SET_CALLER_VERSION) TYPE SWO_KEY_VERS DEFAULT '9999'
    VALUE(NORMALIZED_CONTAINER) TYPE SEU_BOOL DEFAULT 'X'
  EXPORTING
    VALUE(RETURN) LIKE SWOTRETURN
    VALUE(VERB) LIKE SWOTINVOKE-VERB
  TABLES
    CONTAINER LIKE SWCONT.
```

## Parameters

| Parameter Name | Description |
| --- | --- |
| ACCESS | Call type. Possible values:  - G - Get an attribute value - P - Set an attribute value - C - Method call |
| OBJECT | Object key. Semantics depend on parameter `SET_CURRENT_VERSION` (see below). |
| VERB | Name of the attribute or method |
| SYNCHRON | Enforce synchronous method execution |
| UNSORTED\_CONTAINER | Indicates that the container content is not sorted in accordance with the `ELEMENT`, `TAB`, `INDEX` fields |
| SET\_CURRENT\_KEY\_VERSION | If set to `'X'` the object key is expected to adhere to the current key version of the object type. Otherwise the key has to contain valid key information which will be respected. An empty version is interpreted as version 0000. |
| SET\_KEY\_VERSION | The version of the object key can be specified via this parameter. The default value indicates that the parameter is not used. |
| SET\_CALLER\_VERSION | The version that is used for the containers. By default, the version is determined by the version of the key. By setting this parameter to a concrete version you can, for example, instantiate the object type with an old key, and use current container formats for the method calls. |
| NORMALIZED\_CONTAINER | The parameter is relevant if the container contains object references. They have to be represented by key values. If the parameter is set to `'X'`, the runtime expects that each key value adheres to the current key version of the corresponding object type. Otherwise, the key value has to contain the respective version information. |
| RETURN | Return code |
| VERB | Name of the verb (method, attribute, or event) that was accessed |
