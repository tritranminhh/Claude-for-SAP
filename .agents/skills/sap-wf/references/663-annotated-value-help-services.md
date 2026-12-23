# Annotated Value Help Services
Source: https://help.sap.com/docs/ABAP_PLATFORM_NEW/a602ff71a47c441bb3000504ec938fea/ed069d6050574a8dac59e753e0bdc844.html?locale=en-US&version=202510.001

If the service is annotated in a way that affects how values and or the value help dialog are displayed, for example, text arrangement
annotations for code values or hiding any fields in the value help dialog, then the corresponding URI for the annotations must be
provided.

Annotations are typically provided using the catalog service and have URIs of the following scheme:
`/sap/opu/odata/IWFND/CATALOGSERVICE;v=2/Annotations(TechnicalName='<nameOfAnnotationModel>',Version='0001')/$value`

To achieve this, you can redefine or implement or enhance the method IF\_SWF\_FLEX\_IFS\_DEF\_APPL~GET\_TYPE\_DETAILS in the
application-specific callback class for scenario definition data.

For sample implementations of method IF\_SWF\_FLEX\_IFS\_DEF\_APPL~GET\_TYPE\_DETAILS, see the classes CL\_SWF\_FLEX\_DEF\_APPL\_LRA (enhancing
value helps defined in the scenario itself) or CL\_SWX\_EPM\_PO\_FLEX\_SCN (defining value helps directly in the code):

```
METHOD if_swf_flex_ifs_def_appl~get_type_details.
  result = super->if_swf_flex_ifs_def_appl~get_type_details( ).
  result[ ddic_type = 'SWX_HOLTYP' ]-annotation_uri = |/sap/opu/odata/IWFND/CATALOGSERVICE;v=2/Annotations(TechnicalName='SWF_FLEX_DEMO_LEAVEREQ_ANNO_MDL',Version='0001')/$value|.
ENDMETHOD.
```

For text arrangement annotations:

In your main CDS view, make sure that you add the following annotations for the relevant field and model explicitly the association to
the dedicated CDS view:

```
select...
...
association [0..1] to <FieldSpecificCDSView> as _SomeAssociation on $projection.YourField = _SomeAssociation.<yourField>
...
{
...

  @ObjectModel.foreignKey.association: '_SomeAssociation'
  @UI.textArrangement: #TEXT_FIRST
  cast( '' as <some_datatype> ) as YourField,

...

  _SomeAssociation
}
```

Sample CDS view with `TextArrangement` annotation:

> **Note**
>
> **Sample Code**
> ```
> @AbapCatalog.sqlViewName: 'SWFDEMOLRAVH'
> @AbapCatalog.compiler.compareFilter: true
> @AccessControl.authorizationCheck: #NOT_REQUIRED
> @EndUserText.label: 'Value Helps for Leave Request Approval'
> @OData.publish: true
> @ObjectModel.createEnabled: true
> @ObjectModel.usageType.sizeCategory: #S
> @ObjectModel.usageType.serviceQuality: #C
> @ObjectModel.usageType.dataClass: #MIXED
> define view SWF_DEMO_LEAVEREQ_VH
> as select from I_WorkflowFieldValueHelp as Document
> association [0..1] to SWF_DEMO_I_LR_TYPE as _Type on $projection.RequestType = _Type.Type
> {
> key ''                       as dummy,
> @ObjectModel.foreignKey.association: '_Type'
> @UI.textArrangement: #TEXT_FIRST
> cast( '' as swx_holtyp ) as RequestType,
> _Type
> }
> ```
