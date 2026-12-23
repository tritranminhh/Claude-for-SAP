---
name: sap-wf
description: |
  SAP Business Workflow + Flexible Workflow full-detail reference for S/4HANA 2025 FPS01
  (ABAP platform, component BC-BMT-WFM). Covers the Workflow Builder (SWDD/SWDA/SWDS), all
  step types (activity, user decision, fork, loop, wait, condition, container operation,
  process control, web activity, mail, form), tasks and task groups (PFTC_INS/CHG/DIS),
  containers and binding, the Business Object Repository (SWO1, SWO6, delegation, BOR
  macros), agent determination rules (PFAC_*), events and type/instance linkages (SWETYPV,
  SWE2, SWE3, SWEC, SWED, SWEQADM_1, event trace SWEL/SWU0), the Business Workplace and
  workflow inbox (SBWP), substitutes and resubmissions, runtime administration (SWU3,
  SWDC_RUNTIME, SWU_CONT_PERSISTENCE), diagnosis and restart (SWI1, SWUD, SWU2, SWU8/SWU9,
  consistency check SWU4-SWU7), reporting (SWI2_FREQ, SWI2_DEAD, SWI2_DURA, SWI5, SWI11,
  SWI13), extended notifications (SWNCONFIG), UWL visualization (SWFVISU), organizational
  plan (PPOCW/PPOMW/PPOSW, evaluation paths OOAW), Flexible Workflow (scenario editor,
  agent rules, conditions, activities, BAdI SWF_CHECK_ACTION_ALLOWED, SWF_PROCESS_INST_*),
  and integration with SAP Build Process Automation, SAP Workflow Management and SAP Task
  Center (destinations, Cloud Connector, proxy API, AIF and bgRFC monitoring).
  Use for any workflow definition, agent determination, work item, event linkage, deadline,
  BOR object type, or workflow error question. Reads raw section files for full accuracy.
license: proprietary
metadata:
  version: "1.0.0"
  last_verified: "2026-08-05"
  s4hana_release: "S/4HANA 2025 FPS01"
  component: "BC-BMT-WFM"
  doc_version: "202510.001"
  source: "https://help.sap.com/docs/ABAP_PLATFORM_NEW/a602ff71a47c441bb3000504ec938fea/fc563415ab87456293406ad0775ad5ae.html?locale=en-US&version=202510.001"
  source_dir: ".claude/skills/sap-wf/references"
  topic_count: 734
  image_count: 69
---

# SAP Business Workflow — Full Reference

## CRITICAL INSTRUCTION

**For any specific procedure, step-type field, configuration setting or error: READ the section file directly using the Read tool.**
Do NOT rely on training memory — the section files at the path below are the authoritative source.

```
Base path: .claude/skills/sap-wf/references/
```

Diagrams live in `.claude/skills/sap-wf/references/images/` and are linked inline as `![diagram](images/...)`.
Section files cross-link to each other as relative `.md` links — follow them when the answer depends on that detail.

---

## Quick Answers

Common facts, so trivial questions need no file read. Anything beyond this table: open the file.

### Transactions by task — full list in `615-important-transaction-codes.md`

| Task | Transaction |
|---|---|
| Workflow Builder — graphical / alphanumeric / with selection | `SWDD` / `SWDA` / `SWDS` |
| Workflow configuration | `SWDD_CONFIG` |
| Business Workflow Explorer | `SWDM` |
| Task — create / change / display / copy / delete | `PFTC_INS` / `PFTC_CHG` / `PFTC_DIS` / `PFTC_COP` / `PFTC_DEL` |
| Agent-determination rule — create / change / display / delete | `PFAC_INS` / `PFAC_CHG` / `PFAC_DIS` / `PFAC_DEL` |
| Business Object Builder / delegation | `SWO1` / `SWO6` |
| Business Workplace (inbox) | `SBWP` |
| Start a workflow / test a workflow | `SWUI` / `SWUS` |
| **Automatic Workflow Customizing** — check first on a new or failing system | `SWU3` |
| Work item selection — the main analysis entry point | `SWI1` |
| Diagnosis of a failed workflow | `SWUD` |
| Workflow trace on-off / display / delete | `SWU8` / `SWU9` / `SWU10` |
| Workflow RFC monitor | `SWU2` |
| Type linkages / instance linkages | `SWETYPV`, `SWE2` / `SWE3`, `SWEINST` |
| Event trace on-off / display / delete | `SWE4` / `SWEL` / report `RSWELOGD` |
| Raise an event manually / simulate an event | `SWUE` / `SWU0` |
| Event queue administration / browser | `SWEQADM_1` / `SWEQBROWSER` |
| Events from change documents / their workflow settings | `SWEC` / `SWED` |
| Consistency check — standard / customer / workflow task / template | `SWU4` / `SWU5` / `SWU6` / `SWU7` |
| Work items per task / with deadlines / by duration | `SWI2_FREQ` / `SWI2_DEAD` / `SWI2_DURA` |
| Tasks in workflows / task profile / workload analysis | `SWI11` / `SWI13` / `SWI5` |
| Extended notifications for work items | `SWNCONFIG` |
| Work item visualization in the UWL | `SWFVISU` |
| Organizational plan — create / maintain / display | `PPOCW` / `PPOMW` / `PPOSW` |
| Evaluation paths | `OOAW` |
| Runtime / definition-time administrator | `SWDC_RUNTIME` / `SWDC_DEFINITION` |
| Container persistence administration | `SWU_CONT_PERSISTENCE` |

### Key BAdIs — Flexible Workflow & notifications

| BAdI | Purpose | File |
|---|---|---|
| `SWF_CHECK_ACTION_ALLOWED` | Block an inbox / Task Center action for a user | `681-extend-logic-for-inbox-action-processing.md` |
| `SWF_PROCESS_INST_WORKFLOW` | Extend the process instance | `680-extend-process-instance.md` |
| `SWF_PROCESS_INST_SIMULATE` | Workflow simulation | `673-enable-the-simulation-of-workflows.md` |
| `SWF_PUSH_NOTIF1` | Push notifications for work items | `585-enabling-push-notifications.md` |

### Orientation

- **SAP Business Workflow** = classic, modelled in SAP GUI. **Flexible Workflow** = defined in the launchpad on the same engine. **SAP Build Process Automation** = the BTP product, a separate deliverable. `01-workflow.md` compares the three.
- The four building blocks — work item, workflow definition, task, object type — are in `04-technical-principles-of-sap-business-workflow.md`, with the architecture diagram.
- A workflow definition is versioned: activating it generates a runtime version, and running instances keep the version they started with. See `165-versions-of-a-workflow.md`.

---

## Topic → Section File Index

Files are numbered in SAP's TOC order, so neighbouring numbers are sibling topics. Where a
subject spans a run of files the range is given — list the directory to see its members.

### Concepts & orientation

| Topic | Section File(s) |
|---|---|
| Which workflow product to use — Business Workflow vs Flexible vs Build Process Automation | `01-workflow.md` |
| What SAP Business Workflow is, scope | `02-sap-business-workflow.md` |
| How the pieces fit — work item, definition, task, object type, BOR | `04-technical-principles-of-sap-business-workflow.md` |
| Procedure model — what to build in which order | `05-general-procedure-model.md` |
| Which role does what (consultant, developer, agent, administrator) | `06-role-documentation.md`, `07-roles-in-workflow.md` |
| Business Workflow Explorer — browse everything workflow-related | `34-business-workflow-explorer.md` |
| Import / export a workflow between systems | `115-import-and-export-of-a-workflow.md` |
| Transport workflow (change management) | `625-transport-workflow.md` |

### Design time — Workflow Builder (SWDD)

| Topic | Section File(s) |
|---|---|
| Open the Workflow Builder, its four call variants | `148-calling-the-workflow-builder.md` |
| Builder screen areas, options, teamworking | `177-operation-of-the-workflow-builder.md`, `181-workflow-builder-options.md`, `182-teamworking-in-the-workflow-builder.md` |
| Edit / print a definition, insert a workflow into another | `183-edit-workflow-definition.md`, `179-printing-workflows.md`, `178-inserting-workflows-into-existing-workflows.md` |
| What a workflow definition consists of; basic data | `164-definition-of-a-workflow.md`, `166`–`170` |
| Versions, runtime version, effect of changing an active workflow | `165-versions-of-a-workflow.md` |
| Workflow container — declare and use workflow-level data | `171-definition-of-the-workflow-container.md` |
| Add a step to the definition | `173-creating-steps.md` |
| How a workflow can be started (event, manual, condition) | `175-definition-of-options-for-starting-a-workflow.md` |
| Build a condition — the condition editor | `180-condition-editor.md` |
| Top-down modelling, block orientation | `176-top-down-modeling.md`, `184-block-orientation-in-the-workflow-definition.md` |
| Workflow wizards — approval procedures, circulars, others | `149-using-workflow-wizards.md`, `151`–`163` |
| Adjust a delivered workflow without modifying it | `325-workflow-configuration.md` |

### Step types — and their tab pages

Each step type has its own file plus one file per tab page (Control, Outcomes, Conditions,
Deadlines, Programming Exits, Properties, Work Item Display, Other, Change Data). Files `185`–`322`.

| Step type | Start at |
|---|---|
| Activity — call a task; the workhorse. Control/Outcomes/Deadline/Methods tabs | `185-activity.md` (tabs `186`–`226`) |
| User decision — approve / reject | `256-user-decisions.md` (tabs `257`–`271`) |
| Condition / multiple condition | `288-condition.md`, `291-multiple-condition.md` |
| Fork — parallel branches, n-of-m | `317-forks.md`, `320-implementation-options-for-parallel-processing.md` |
| UNTIL / WHILE loop | `311-until-loops.md`, `314-while-loops.md` |
| Wait step — wait for an event | `297-wait-step.md` |
| Container operation — assign / compute values | `305-container-operation.md` |
| Process control — cancel workflow, set obsolete | `308-process-control.md` |
| Event creator — raise an event from a step | `294-event-creator.md` |
| Mail transmission | `240-mail-transmission.md` |
| Form step | `246-form-steps.md` |
| Document from a template | `272-document-from-a-template.md` |
| Web activity | `227-web-activity.md` |
| Ad hoc anchor — insert steps at runtime | `321-ad-hoc-anchor.md` |

### Tasks, task groups, containers & binding

| Topic | Section File(s) |
|---|---|
| Tasks and task groups — overview, PFTC | `326-tasks-and-task-groups.md` |
| Create / maintain a task | `327-creating-and-maintaining-tasks.md`, `328` |
| Multistep task (workflow template) basic data | `329-definition-of-a-multistep-task.md`, `330` |
| Define a task group | `331-definition-of-a-task-group.md` |
| Containers — task, method, event | `332-definition-of-a-container.md`, `333`, `334` |
| **Binding** — pass data between containers; usual cause of "value is empty" | `335-definition-of-binding.md`, `336`–`340` |
| Binding editor operation | `341-operation-of-the-binding-editor.md` |
| SAPscript / document steps in a workflow | `343-document-processing.md`, `344`–`347` |
| Determine the agent of a later step dynamically | `348-specifying-agents-of-subsequent-steps-dynamically.md`, `349` |
| Copy tasks into another plan version | `350-copying-tasks-into-another-plan-version.md` |

### Business Object Repository (SWO1) — files `351`–`467`

| Topic | Section File(s) |
|---|---|
| Business Object Builder overview | `351-business-object-builder.md` |
| Create / edit / release an object type | `352-maintenance-of-object-types-bor.md`, `353`–`358` |
| Define attributes, methods, events, key fields | `359-definition-of-object-type-components-bor.md`, `360`–`393` |
| Implementation program — BOR macros, container macros | `394-programming-in-the-implementation-program-bor.md`, `395`–`456` |
| Extend a delivered object type / delegation (SWO6) | `457-extending-and-adapting-object-types-bor.md`, `458`–`460` |
| Object type `SELFITEM` — the work item itself | `461-object-type-selfitem.md` |
| Object type `WF_TASK` | `463-object-type-wf-task.md` |
| Object types `FORM`, `FORMABSENC` | `464-object-type-form.md`, `465-object-type-formabsenc.md` |
| What the BOR is | `466-business-object-repository.md` |

### Agent determination & organizational plan

| Topic | Section File(s) |
|---|---|
| How agent determination works — possible / responsible / excluded agents | `497-rule-resolution.md`, `498-rule.md`, `499` |
| Define an agent-determination rule (PFAC) — all rule categories | `500-definition-of-an-agent-determination-rule.md`, `501`–`518` |
| WebFlow rule | `519-definition-of-a-webflow-rule.md` |
| Organizational plan — build and maintain (PPOCW/PPOMW) | `14-organizational-plan.md`, `475-organizational-plan.md` |
| Org-plan screen areas, validity, object search | `15-working-with-screen-areas.md`, `16`–`33` |
| Which org data workflow actually evaluates | `617-workflow-relevant-data-for-organizational-management.md` |
| Evaluation paths (OOAW) | `618-using-evaluation-paths.md`, `619` |

### Events & linkages

| Topic | Section File(s) |
|---|---|
| Events overview — how the system starts a workflow | `476-using-events.md` |
| Ways to create events — change documents, status management, LIS, message control, BTE | `477-event-creation.md`, `478`–`490` |
| Type linkage / instance linkage — activate the workflow start | `491-using-linkages.md`, `492`, `493` |
| Event simulation — why did my workflow not start | `494-event-simulation.md` |
| Raise an event for testing | `495-creation-of-events-for-test-purposes.md` |
| Event trace | `496-event-trace.md` |
| Event manager administration, event queue | `535-event-manager-administration.md`, `536`–`544` |

### Starting & testing workflows

| Topic | Section File(s) |
|---|---|
| Ways to start a task or workflow | `468-starting-tasks-and-workflows.md` |
| Start manually (SWUI) | `469-starting-workflows-manually.md` |
| Test a workflow (SWUS) | `470-testing-workflows.md` |
| Transactions for workflow start | `472-transactions-for-workflow-start.md` |
| Start from a message | `473-starting-workflows-or-tasks-from-messages.md` |
| Start conditions | `474-start-conditions-for-workflows.md` |
| Demo and test workflows shipped by SAP | `146-demo-and-test-workflows.md` |

### Runtime — Business Workplace & work items (SBWP)

| Topic | Section File(s) |
|---|---|
| Business Workplace workflow functions | `35-business-workplace-workflow-functions.md` |
| Execute, forward, reserve, replace, reject a work item | `36-using-work-items.md`, `37`–`53` |
| Workflow settings — including **substitute during absence** | `54-workflow-settings.md`, `57-defining-a-substitute-during-a-users-absence.md` |
| Workflow inbox — grouping, views, columns | `63-workflow-inbox.md`, `64`–`83` |
| Outbox, resubmissions, work item preview | `84-workflow-outbox.md`, `85-workflow-resubmissions.md`, `86-work-item-preview.md` |
| The agent's own guide to the Business Workplace | `521-workflow-agent.md`, `522-working-with-the-business-workplace.md` |
| Ad hoc workflow / review workflow at runtime | `91-ad-hoc-workflow.md`, `95-review-workflow.md` |
| Forms in Business Workflow | `96-forms-in-business-workflow.md`, `97`–`109` |
| WebFlow, web services | `88-webflow-function.md`, `110-using-web-services.md`, `624-sap-business-workflow-webflow.md` |

### Administration, monitoring & troubleshooting

| Topic | Section File(s) |
|---|---|
| Administration overview | `524-business-workflow-administration.md`, `525-workflow-system-administration.md` |
| **Automatic Workflow Customizing (SWU3)** — run first on any new or failing system | `526-automatic-workflow-customizing.md` |
| Task-specific customizing — assign agents to tasks | `527-customizing-for-tasks-and-workflows.md` |
| Runtime administration — deadline job, container persistence, locks | `528-workflow-runtime-administration.md`, `529`–`534` |
| **Diagnose a failed workflow (SWUD)** | `611-error-diagnosis.md` |
| Work item selection (SWI1) — find the work item first | `609-work-item-selection.md` |
| Consistency check (SWU4-SWU7) | `612-consistency-check.md` |
| Workflow RFC monitor, workflow trace | `533-workflow-rfc-monitor.md`, `534-workflow-trace.md` |
| Extended notifications — mail the agents (SWNCONFIG) | `545-extended-notifications-for-sap-business-workflow.md`, `546`–`584` |
| Push notifications | `585-enabling-push-notifications.md`, `586`, `587` |
| Work item visualization in the UWL (SWFVISU) | `588-work-item-visualization-in-the-universal-worklist-uwl.md` |
| Display work item container / XML documents / define web server | `589`, `590-displaying-xml-documents.md`, `591-defining-the-web-server.md` |
| Workflow authorizations | `613-authorization-management.md` |
| Transport and client copy of workflow objects | `614-transport-and-client-copy.md` |
| Organizational Management administration | `616-organizational-management-administration.md` |

### Reporting & analysis

| Topic | Section File(s) |
|---|---|
| Workflow Information System (WIS) | `592-workflow-information-system.md`, `593`–`608` |
| Work item analysis — per task, deadlines, duration | `118-work-item-analysis.md` |
| Workload analysis | `119-workload-analysis.md` |
| Task analysis (SWI11/SWI13) | `610-task-analysis.md` |
| Evaluating workflows as process controller | `116-process-controller.md`, `117-evaluation-of-workflows.md` |
| Manage Workflows app (Fiori) | `120-business-process-specialist.md`, `121-manage-workflows-app.md` |

### Flexible Workflow (launchpad-defined)

| Topic | Section File(s) |
|---|---|
| What Flexible Workflow is, its components | `650-flexible-workflow.md`, `651-flexible-workflow-components.md` |
| Artifacts a developer must supply to enable a scenario | `652-artifacts-for-integrating-the-workflow-capability.md` |
| Create a scenario / callback classes / custom attributes | `653-create-a-scenario.md`, `654-implement-callback-classes.md`, `655-create-custom-attributes.md` |
| Agent rules, incl. Responsibility Management | `656-agent-rules.md`, `657`, `658` |
| Conditions and their value help | `659-conditions.md`, `660`–`664` |
| Activities — approval step, review step, exception handling, extension workflow | `665-activities.md`, `666`–`671` |
| Email notifications, workflow simulation | `672-enable-email-notifications.md`, `673-enable-the-simulation-of-workflows.md`, `678-prepare-email-notifications.md` |
| Build a flexible workflow as a business user | `677-create-a-flexible-workflow.md` |
| Activate the scenario | `676-activate-the-workflow-scenario.md` |
| Decision reasons, deactivate inbox actions | `674-edit-decision-reasons.md`, `675-edit-profiles-to-deactivate-inbox-actions.md` |
| Fiori launchpad notifications | `679-customize-sap-fiori-notifications-for-the-launchpad.md` |
| Extend process instance / inbox action logic / comments | `680`, `681-extend-logic-for-inbox-action-processing.md`, `682` |
| Preparing the workflow capability, task container, mapping exceptions | `683`–`686` |

### Integration with BTP services

| Topic | Section File(s) |
|---|---|
| SAP Build Process Automation — host, Cloud Connector, destination, scopes, test | `688-configuring-the-sap-build-process-automation-integration.md`, `689`–`694` |
| Trigger Build Process Automation from SAP Business Workflow | `695-integrating-the-workflow-capability-using-sap-business-workf.md` |
| Proxy API — classic ABAP and RAP | `696`, `697-development-in-classic-abap.md`, `698-development-in-abap-restful-application-programming-model-ra.md` |
| Build Process Automation AIF monitoring | `699-aif-monitoring.md`, `700`, `701` |
| Extensibility with SAP Build | `702-integrating-extensibility-with-sap-build.md` |
| SAP Workflow Management — workflow capability setup and monitoring | `704`–`719` |
| Process Visibility capability — setup, context BAdIs, monitoring | `720`–`728` |
| SAP Task Center — URL settings, Cloud Connector, tile, AIF monitoring | `729`–`737` |
| bgRFC monitor — integration message backlog | `719-bgrfc-monitor.md`, `728` |

### Tutorials & demo scenarios

| Topic | Section File(s) |
|---|---|
| Tutorial: build a workflow end to end, 16 units | `123-tutorial-workflow-modeling.md`, `124`–`144` |
| Tutorial: maintain the organizational plan, 3 units | `09-tutorial-maintaining-the-organizational-plan.md`, `10`–`12` |
| Demo: Notification of Absence — tasks, rule, workflow, customizing | `627-demo-example-editing-notifications-of-absence.md`, `628`–`641` |
| Demo: Approving Purchase Orders (EPM) | `642-demo-example-approving-purchase-orders.md`, `643`–`646` |
| Workflow scenarios delivered by applications | `621-workflow-scenarios.md`, `622`, `623` |

---

## Answering Rules

1. Never answer a procedural or configuration question from memory — open the section file.
2. Quote transaction codes, task IDs, object types, BAdI names and field names exactly as written in the source.
3. **"My workflow did not start"** → events first: type linkage active (`491`), event actually raised (`496` trace, `494` simulation), then start conditions (`474`).
4. **"The work item went to the wrong person"** → agent determination: rule resolution (`497`), the rule definition (`500`), then task-specific customizing (`527`).
5. **"The container value is empty"** → binding (`335`–`341`) before anything else.
6. **"Nothing works on this system"** → `SWU3` Automatic Workflow Customizing (`526`) before any deeper analysis.
7. When a section links to a sibling file, follow it if the answer depends on that detail.
8. This reference covers **S/4HANA 2025 FPS01, doc version 202510.001**. State that when behaviour is release-dependent.
9. `help.sap.com` links inside the section files point at *other* ABAP platform deliverables (Screen Painter, Organizational Management, and so on). Those are outside this skill — say so rather than guessing their content.
10. **My Inbox / Fiori-side questions** — installing My Inbox, task providers, Task Gateway, Fiori roles and catalogs — are not in this deliverable. Hand off to **sap-wf-training**. What *is* here: `SWFVISU` visualization (`588`), deactivating inbox actions (`675`), and the `SWF_CHECK_ACTION_ALLOWED` BAdI (`681`).
11. If the answer is not in the references, say so — do not fill the gap with training memory.

---

## Related Skills

- **sap-wf-training** — companion skill from SAP Learning course BIT602. Go there for what this
  deliverable does not cover: **installing and setting up the My Inbox app** (`/IWFND/MAINT_SERVICE`,
  `TASKPROCESSING`, `SICF`), task providers, the Task Gateway, PFCG roles and catalogs for Fiori,
  My Inbox BAdIs (`WF_TASK_SUPPORT`, `WF_ATTACHMENT_PROVIDER`, `WF_COMMENT_PROVIDER`,
  `SWF_WI_FORWARD_AGENTS_GET`), `SWF_USER_ATTR` dynamic attributes, Responsibility Management,
  and SAP's tool-choice and migration decision trees. It is training material, not release-pinned
  documentation — this skill stays the authority for engine behaviour.
- **sap-abap** — BOR implementation programs, workflow BAdI and class implementations
- **sap-abap-cds** — CDS views over workflow data for reporting
- **sap-btp-integration-suite**, **sap-btp-connectivity** — destinations and Cloud Connector for the BTP integration chapters
- **sapui5**, **sap-fiori-tools** — My Inbox and Manage Workflows app extensions
