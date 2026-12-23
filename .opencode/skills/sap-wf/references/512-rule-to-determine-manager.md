# Rule to Determine Manager
Source: https://help.sap.com/docs/ABAP_PLATFORM_NEW/a602ff71a47c441bb3000504ec938fea/4eeb37d00e7157eae10000000a421bc1.html?locale=en-US&version=202510.001

## Use

This standard SAP agent determination rule determines the manager of an object in Organizational Management. The rule uses the function module `SWX_GET_MANAGER`, which requires an Organizational Management object as an import parameter.

Often, you use this rule to find the manager of the initiator of a workflow, or the manager of the actual agent of a step. The `_WF_Initiator` element of the workflow container and **\_** `WI_Actual_Agent` element of the task container are used to store the user names in a fourteen-character text field in accordance with the `RHOBJECTS-OBJECT` reference. Binding, therefore, must be defined for the `Org_Object` element of the rule container.

As an example, rule `00000168` is also used in the example demo for processing a notification of absence. For more information, see: [Demo Examples: Editing Notifications of Absence](627-demo-example-editing-notifications-of-absence.md)

## Structure

|  |  |
| --- | --- |
| Rule: | `00000168` |
| Abbreviation: | `Manager` |
| Description: | **Manager of...** |

The `SWX_GET_MANAGER` function module is used to define this rule.

## Integration

The organizational plan of the enterprise is used for rule resolution.

The link between an employee and his or her manager can be depicted in the organizational plan by two different relationships:

- Indication of the **chief position** for an organizational unit (position "manages" organizational unit, relationship `A/B012`).
- Direct reporting structure between positions (position "reports to" position, relationship `A/B002`).
