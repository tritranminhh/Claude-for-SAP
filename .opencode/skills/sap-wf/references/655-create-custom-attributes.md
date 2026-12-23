# Create Custom Attributes
Source: https://help.sap.com/docs/ABAP_PLATFORM_NEW/a602ff71a47c441bb3000504ec938fea/8bcc7896273c41d5b0062f4abc2d4e07.html?locale=en-US&version=202510.001

Custom attributes allow you to expose business-relevant data along with workflow task
data. They're relevant for taking a decision regarding the task and can be prominently
exposed in the Inbox of the user who processes it.

You can define custom attributes for SAP Business Workflow and flexible workflow tasks.

We recommend that you define custom attributes by using a CDS entity that has the same key fields as the leading object that is connected
to the workflow task or workflow scenario.

You can only use the CDS-based configuration for tasks or scenarios with an attached leading object. When generating the runtime data, the name
of the CDS entity and corresponding CDS entity field are used to resolve the value for the custom attribute that was specified in one of
the following transactions:

- SWF\_USER\_ATTR\_DEF used for application development
- SWF\_USER\_ATTR\_CUST used for partner or on-premise-customer development

The chosen CDS entity must have the annotation `@Workflow: { enabledFor: [ #CUSTOM_TASK_ATTRIBUTES ] }` if it's used in one of the
listed transactions.

If the CDS entity field chosen is an amount or value field and carries one of the `@Semantics.amount.currencyCode` or
`@Semantics.quantity.unitOfMeasure` annotation, then the corresponding currency or unit information is in addition
exposed to the frontend. Note that not all inboxes support the visualitzation of these annotations. The task cards on the SAP S/4HANA
Product home page – My Home do. In this case, the label of the corresponding column is taken from the `@EndUserText.label`
given in the CDS entity.

Note that the annotation referencing the currency or unit of measure is evaluated while
defining the custom attribute. This means, if those annotations in the CDS view are
changed after the custom attribute was maintained, then these changes aren't evaluated.
If such changes occur, then we recommend that you remove and re-create the custom
attribute.
