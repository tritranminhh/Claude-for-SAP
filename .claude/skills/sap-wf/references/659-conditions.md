# Conditions
Source: https://help.sap.com/docs/ABAP_PLATFORM_NEW/a602ff71a47c441bb3000504ec938fea/eb54282176bb4aeb9a9f0dc0edce96db.html?locale=en-US&version=202510.001

You can define multiple conditions that can be assigned to a step in the Manage Workflows app to determine if it should be executed or
skipped.

Conditions can contain up to 2 parameters that can have a value help. Currently, the following types of parameters are supported:

- String
- Integer
- Long
- Decimal
- Boolean
- Date
- Time

In the Manage Workflows app, conditions are available from a list of conditions defined previously in the scenario editor. Depending on the
selected condition 0, 1, or 2 parameters must be entered.

## Customer-Owned Condition

Customers can add own conditions by using the enhancement spot SWF\_PROCESS\_WORKFLOW\_CONDITION. It contains the BAdI implementations
SWF\_WORKFLOW\_CONDITION\_DEF and SWF\_WORKFLOW\_CONDITION\_EVAL.

BAdI implementation SWF\_WORKFLOW\_CONDITION\_DEF is based on interface IF\_SWF\_FLEX\_IFS\_CONDITION\_DEF with method GET\_CONDITIONS to add
conditions. The method, constants, and types are documented in ABAP doc.

BAdI implementation SWF\_WORKFLOW\_CONDITION\_EVAL is based on interface IF\_SWF\_FLEX\_IFS\_CONDITION\_EVAL with method EVALUATE\_CONDITION. It
is called to evaluate the values for customer-owned conditions. The method, constants, and types are documented in ABAP doc.

IF\_SWF\_FLEX\_IFS\_CONDITION\_EVAL~EVALUATE\_CONDITION is only called for conditions, which have been added by
IF\_SWF\_FLEX\_IFS\_CONDITION\_DEF~GET\_CONDITIONS.

Conditions added by IF\_SWF\_FLEX\_IFS\_CONDITION\_DEF~GET\_CONDITIONS must be evaluated by
IF\_SWF\_FLEX\_IFS\_CONDITION\_EVAL~EVALUATE\_CONDITION.

The framework ensures that the logical operators (AND/OR) are correctly taken into account.
