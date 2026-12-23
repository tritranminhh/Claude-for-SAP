# Prerequisites
Source: https://help.sap.com/docs/ABAP_PLATFORM_NEW/a602ff71a47c441bb3000504ec938fea/40f08868ffb94fc6a0f3c3156bf89e6d.html?locale=en-US&version=202510.001

See this list of necessary preparations for using value help.

- The OData service must allow the creation of the entity containing the relevant property (`CDS Annotation:
  @ObjectModel.createEnabled: true`). This is because the input field on the UI must be created dynamically as a
  SmartField, bound to the property. This also requires that an entry of the entity is created dynamically.
- The property must have an annotation for value help definition, for example,

  `@Consumption.valueHelpDefinition:[{entity:{name: '<referencedEntity>', element: '<property>'}}]`.

  Foreign key associations and exposing them in the view are no longer necessary (as long as you don't require annotations for text
  arrangement of code values).
- If a new service is provided, we recommend that you use the view `I\_WorkflowFieldValueHelp`
  as a dummy persistence and define properties as constants with appropriate types. This is to prevent that the service is misused
  to POST unwanted data to the system, since it is technically required to allow creation of entities in the service. The view must
  be a VDM view of type `#CONSUMPTION`. Therefore, it cannot select directly from the
  database table. Instead, it should use the above dummy view. A selection on the view does not return any data, and the view is
  ideally exposed as OData service using the annotation `@OData.publish: true`.
- A search help for a user should have an associated CDS view and the annotation `@ObjectModel.foreignKey.association:
  '_WorkflowUser' additionally`.
- The referenced view in the value help definition annotations must contain the annotations for
  `@ObjectModel.text.element`, `@Semantics.text: true`, and `@Semantics.name.fullName:
  true` (applies only for people picker value helps) at the appropriate fields. Then, for code values or users the
  corresponding texts or names are displayed in the value help.
- Appropriate authorizations in the referenced CDS views are implemented. This is especially important for People Picker, which must
  adhere to the Data Protection and Privacy rules.
- Business users, who model the processes and use the value help, must have privileges to read from the OData service providing the
  value help.

For more information on providing value help, see [Providing Value Help](https://help.sap.com/docs/btp/sap-abap-restful-application-programming-model/providing-value-help?q=%40Consumption.valueHelpDefinition).
