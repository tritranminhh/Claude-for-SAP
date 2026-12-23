# Create a Responsibility Management Rule
Source: https://help.sap.com/docs/ABAP_PLATFORM_NEW/a602ff71a47c441bb3000504ec938fea/fa8f9a79b9cd4f6d91758a6babf97bfa.html?locale=en-US&version=202510.001

Responsibility management rules are displayed as agent rules and can be used to define the recipients for a particular
activity.

## Context

If responsibility management rules are assigned to the scenario definition, they are also displayed on the **Agent
Rules** tab. Their number is added to the rules counter. Although you can't maintain responsibility management rules in
the scenario editor, you get an overview of the rules (agent rules, team functions, and teams) that are exposed as reusable agent
rules for the scenario. The following standard workflow responsibility rule is available through Unified Responsibility
Management:

| Rule ID | Description | Parameters |
| --- | --- | --- |
| WF\_INITIATOR | Workflow Initiator | \_WF\_INITIATOR (element in data source: S\_\_\_WF\_INITIATOR) |

## Procedure

1. Start transaction SM34 and open maintenance view RSM\_VC\_CNTXT\_AGENTRULE\_MAP\_S.
2. Add your scenario with the context type S/4HANA FLEXIBLE WORKFLOW.
3. Map the responsibility management rule to an agent rule for the scenario.
4. Enter a description that users will see in the SAP Fiori UIs.
5. Map the rule parameters to the elements in the scenario context (data container).

   System elements in the container (starting with "\_") are exposed with the prefix "S\_\_".
