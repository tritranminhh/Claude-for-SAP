# SWO_CREATE
Source: https://help.sap.com/docs/ABAP_PLATFORM_NEW/a602ff71a47c441bb3000504ec938fea/b6a2c5c7de8649989665e259dc0f53aa.html?locale=en-US&version=202510.001

## Syntax

```
FUNCTION SWO_CREATE
  IMPORTING
    VALUE(OBJTYPE) LIKE SWOTOBJID-OBJTYPE DEFAULT SPACE
    VALUE(OBJKEY) LIKE SWOTOBJID-OBJKEY DEFAULT SPACE
    VALUE(OBJNAME) LIKE TOJTB-EDITELEM DEFAULT SPACE
    VALUE(LOGICAL_SYSTEM) LIKE SWOTOBJID-LOGSYS DEFAULT SPACE
    VALUE(USE_DIALOG_RFC) TYPE FLAG DEFAULT SPACE
    VALUE(SET_CURRENT_KEY_VERSION) TYPE FLAG DEFAULT 'X'
    VALUE(SET_KEY_VERSION) TYPE AS4VERS DEFAULT '9998'
    VALUE(SET_CALLER_VERSION) TYPE AS4VERS DEFAULT '9999'
  EXPORTING
    VALUE(OBJECT) LIKE SWOTRTIME-OBJECT
    VALUE(RETURN) LIKE SWOTRETURN
  EXCEPTIONS
    NO_REMOTE_OBJECTS.
```

## Parameters

| Parameter Name | Description |
| --- | --- |
| OBJTYPE | Technical identifier of the object type |
| OBJKEY | Semantics depend on `SET_CURRENT_KEY_VERSION` parameter |
| OBJNAME | Name of object type |
| LOGICAL\_SYSTEM | Logical system where the instance is to be created |
| USE\_DIALOG\_RFC | Provided that a special destination for dialog users has been maintained for the specified logical system, this destination will be used. |
| SET\_CURRENT\_KEY\_VERSION | If set to ‘X’, the object key is expected to adhere to the current key version of the object type. Otherwise the key has to contain valid key information that will be adhered to. An empty version is interpreted as version 0000. |
| SET\_KEY\_VERSION | The version of the object key can be specified using this parameter. The default value indicates that the parameter is not used. |
| SET\_CALLER\_VERSION | The version that is used for the containers. By default, this version is determined by the version of the key. By setting this parameter to a concrete version you can, for example, instantiate the object type with an old key, and use current container formats for the method calls. |
| OBJECT | Reference of the newly created version |
| RETURN | Return code |
