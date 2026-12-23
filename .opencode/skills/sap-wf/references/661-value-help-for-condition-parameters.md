# Value Help for Condition Parameters
Source: https://help.sap.com/docs/ABAP_PLATFORM_NEW/a602ff71a47c441bb3000504ec938fea/4d7d08a8c35e47438706259afcc91e13.html?locale=en-US&version=202510.001

To provide value help for entering condition parameter values in the modeling apps Manage Workflow and Reusable Workflow Component, you
must specify details about the OData service providing the value help.

To create the value help, you have these options:

- Create the entries in the scenario editor, see [Assign Condition Parameters](664-assign-condition-parameters.md "Provide value help for entering condition parameter values in the modeling apps Manage Workflow and Reusable Workflow Component.").
- Create the entries programmatically in the application callback class for scenario definition data in method GET\_TYPE\_DETAILS.

For each datatype that defines a parameter, you can specify a value help with details. The information that must be provided is:

- The OData service path
- An OData entity of that service
- A property in that OData entity that refers to the appropriate data type and is associated to an entity providing the value
  help.

You can either reference an already existing OData service or provide a new OData service dedicated to the value help.

Dummy reuse CDS view `I\_WorkflowFieldValueHelp`:

```
@AbapCatalog.sqlViewName: 'IWRKFLWFLDVALHEL'
@AbapCatalog.compiler.compareFilter: true
@AccessControl.authorizationCheck: #NOT_REQUIRED
@EndUserText.label: 'Wrapper view for Workflow value helps'
@VDM.viewType: #BASIC
@ObjectModel.usageType.serviceQuality: #C
@ObjectModel.usageType.sizeCategory: #M
@ObjectModel.usageType.dataClass: #META
@ClientHandling.algorithm: #SESSION_VARIABLE
define view I_WorkflowFieldValueHelp
  as select from swf_flex_ifs_vh
{
  key swf_flex_ifs_vh.client as SAPClient,
      ''                     as WorkflowFieldValueHelpValue
}
```

Sample CDS view `S\_EPM\_WF\_C\_VH`:

> **Note**
>
> **Sample Code**
> ```
> @AbapCatalog.sqlViewName: 'SEPM_WF_C_VH'
> @AbapCatalog.compiler.compareFilter: true
> @AccessControl.authorizationCheck: #NOT_REQUIRED
> @EndUserText.label: 'Value Helps for EPM'
> @OData.publish: true
> @ObjectModel.createEnabled: true
> @VDM.viewType:#CONSUMPTION
> define view S_EPM_WF_C_VH
> as select from I_WorkflowFieldValueHelp as Document
> {
> key ''                                  as dummy,
> @Consumption.valueHelpDefinition:[{entity:{name: 'SEPMRA_C_CountryVH', element: 'Country'}}]
> cast( '' as snwd_country )          as Country,
> @Consumption.valueHelpDefinition:[{entity:{name: 'SEPMRA_C_CurrencyValueHelp', element: 'Currency'}}]
> cast( '' as snwd_curr_code )        as Currency,
> @Consumption.valueHelpDefinition:[{entity:{name: 'S_EPM_WF_PRODCAT_VH', element: 'ProductCategory'}}]
> cast( '' as snwd_product_category)  as ProductCategory,
> @Consumption.valueHelpDefinition:[{entity:{name: 'S_EPM_WF_USER', element: 'SystemUser'}}]
> cast( '' as syuname)                as Username
> }
> ```

People Picker: Sample referenced CDS view `S\_EPM\_WF\_USER`:

> **Note**
>
> **Sample Code**
> ```
> @EndUserText.label: 'EPM Demo: User/Employee'
> @VDM.viewType:#BASIC
> @AccessControl.authorizationCheck: #NOT_REQUIRED
> @ObjectModel.representativeKey: 'SystemUser'
> @AbapCatalog.sqlViewName: 'SEPM_WF_USER'
> @ObjectModel.usageType.serviceQuality:#A
> @ObjectModel.usageType.sizeCategory:#S
> @ObjectModel.usageType.dataClass: #META
> define view S_EPM_WF_USER
> as select from    SEPM_I_Employee as Document
> left outer join I_User          as User  on User.UserID = Document.SystemUser
> left outer join usrefus         as Alias on Alias.useralias = Document.SystemUser
> {
> @ObjectModel.readOnly: true
> @ObjectModel.text.element: [ 'FullName' ]
> key coalesce( User.UserID, Alias.bname ) as SystemUser,
> Document.Employee,
> Document.FirstName,
> Document.LastName,
> @Semantics.text: true
> @Semantics.name.fullName: true
> Document.FullName
> }
> where
> User.UserID is not null
> or Alias.bname is not null
> ```

Value Help: Sample referenced CDS view `S\_EPM\_WF\_PRODCAT\_VH`:

> **Note**
>
> **Sample Code**
> ```
> @AbapCatalog.sqlViewName: 'SEPM_WF_PRDCATVH'
> @AbapCatalog.compiler.compareFilter: true
> @AccessControl.authorizationCheck: #CHECK
> @EndUserText.label: 'Product Category Value Help'
> define view S_EPM_WF_PRODCAT_VH
> as select from SEPMRA_I_ProductCategory as Document
> {
> @ObjectModel.text.element: [ 'MainProductCategory' ]
> key Document.ProductCategory,
> @Semantics.text: true
> Document.MainProductCategory
> }
> ```
