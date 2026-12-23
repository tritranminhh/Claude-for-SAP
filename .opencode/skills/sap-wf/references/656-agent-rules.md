# Agent Rules
Source: https://help.sap.com/docs/ABAP_PLATFORM_NEW/a602ff71a47c441bb3000504ec938fea/a1224593146b40e7b783ab4492ee28ff.html?locale=en-US&version=202510.001

Agent rules can be used in the Manage Workflows Application to assign a recipient to a step or notification.

Rules can be simple expressions that evaluate to a single user, for example, the workflow initiator. But they can also be a complex
calculation resulting in a set of users.

There are the following general types of agent rules.

- Rules that are directly assigned to the scenario

  These rules are directly added in the **Agent Rules** tab of the scenario editor.

  Agent rules of type rule are maintained in transaction PFAC, roles in transaction PFCG. Other types, for example, excluded
  expressions are part of Organizational Management of HR (human resources).

  Once a new workflow scenario is created, there are automatically the following standard agent rules available:

  - `workflowInitiator`

    Initiator of Workflow
  - `superiorOfWorkflowInitiator`

    Manager of Workflow Initiator
  - `workflowSystemAdministrator`

    Workflow System Administrator

  If one of these standard agent rules is not required for the targeted use case, it can be deleted before activating the
  scenario.
- Responsibility management rules

  These rules are created and assigned using the Responsibility Management framework. If there are rules available for the scenario,
  they are displayed in the **Display Assigned Responsibility Rules** section.

  In the Responsibility Management framework, it's also possible to define for which artifacts within Manage Workflows the rule are available,
  see [Create a Responsibility Management Rule](658-create-a-responsibility-management-rule.md "Responsibility management rules are displayed as agent rules and can be used to define the recipients for a particular activity.").

  For example, one rule might only be relevant to determine the recipient of a task in my inbox while another is only relevant for
  email notifications.

  Check boxes to the right of the list of responsibility management rules display the availability.

Responsibility rules can't be created using the scenario editor (see [Create a Responsibility Management Rule](658-create-a-responsibility-management-rule.md "Responsibility management rules are displayed as agent rules and can be used to define the recipients for a particular activity.")). However, the
scenario developer can see which responsibility rules (agent rules, team functions and teams) are exposed as reusable agent rules for
the scenario. This is also important information for development support. The scenario ID is used for the responsibility rule context
ID and you can maintain it in the Scenario Editor. The default value for the ID continues to be the scenario ID that you can't change.
But if you copy a scenario and want to reuse the responsibility rules, then you can adapt the context ID.

## Mitigation for Agent Rules (no agent found)

When the agent rule that is configured in Manage Workflows isn't able to return an agent when resolving the agents for a task at
runtime, the workflow instance goes into error.

The application can programmatically react to this use case by providing an agent as a mitigation. This can be achieved by implementing
the method MITIGATE\_AGENT\_RULE\_EVALUATION of the provided scenario runtime class.

## Notification of Agent Rule Exception Situation

When resolving the agents for a task at runtime, if the defined agent rule isn't able to return an agent, and the mitigation doesn't return an
agent either, the callback method ON\_NO\_AGENT\_FOUND is called. The application can react to this situation, for example, by sending a
notification to the administrator.
