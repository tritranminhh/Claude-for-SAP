# SWO_DIALOG_OBJECT_KEY_EDIT
Source: https://help.sap.com/docs/ABAP_PLATFORM_NEW/a602ff71a47c441bb3000504ec938fea/f636b557bdcc4fa4a8a11051481ecbf8.html?locale=en-US&version=202510.001

## Syntax

```
FUNCTION SWO_DIALOG_OBJECT_KEY_EDIT
  IMPORTING
    VALUE(DISPLAY) LIKE SWOTEDITOR-DISPLAY DEFAULT SPACE
    VALUE(OBJTYPE) LIKE SWOTOBJID-OBJTYPE
    VALUE(TITLE) LIKE SWOTBASDAT-SHORTTEXT DEFAULT SPACE
    VALUE(OBJKEY) LIKE SWOTOBJID-OBJKEY DEFAULT SPACE
    VALUE(SET_CURRENT_KEY_VERSION) TYPE FLAG DEFAULT 'X'
  EXPORTING
    VALUE(CHANGED) LIKE SWOTEDITOR-CHANGED
    VALUE(RETURN) LIKE SWOTRETURN
    VALUE(OBJKEY) LIKE SWOTOBJID-OBJKEY
    VALUE(LOGICAL_SYSTEM) LIKE SWOTOBJID-LOGSYS.
```

## Remark

This function module displays a dialog that contains the key fields of an object type
instance. The key can be displayed or edited.

If the object type implements technical ID mapping (for example, if
`get_logical_structure_name` method actually returns a structure
name), the object key is first converted into its logical representation. The user
sees and edits the logical representation only. Afterwards, it is converted back
into the technical key.

## Parameters

| Parameter Name | Description |
| --- | --- |
| DISPLAY | 'X' - Input is not editable |
| OBJTYPE | Technical identifier of the object type |
| TITLE | Dialog title |
| OBJKEY | Object key. Semantics depend on parameter I\_SET\_CURRENT\_VERSION (see below). The returned value is the edited key, converted to the current key version format. |
| SET\_CURRENT\_KEY\_VERSION | If set to ‘X’, the object key is expected to adhere to the current key version of the object type. Otherwise the key has to contain valid key information that will be adhered to. An empty version is interpreted as version 0000. |
| CHANGED | 'X' - Input has been changed |
| RETURN | Return code |
| TITLE | Dialog title |
| LOGICAL\_SYSTEM | Logical system where the instance is to be created |
