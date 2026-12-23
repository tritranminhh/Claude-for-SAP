---
name: sap-wf-training
description: |
  SAP Learning course BIT602 "SAP Workflow — Overview, Basics, Strategy and Extensibility",
  captured as a reference. Covers the parts of workflow that live outside the ABAP platform
  product documentation: installing and setting up the SAP Fiori My Inbox app (activate the
  TASKPROCESSING OData service in /IWFND/MAINT_SERVICE, activate the UI5 service in SICF,
  launchpad access), adding SAP Business Workflow and SAP NetWeaver BPM systems as task
  providers, the Task Gateway service and /IWPGW/TASKPROCESSING, gateway scenario and
  catalogs, PFCG roles for Fiori, My Inbox BAdIs (enhancement spot
  /IWWRK/ES_WF_WI_BEFORE_UPD_IB, WF_TASK_SUPPORT, WF_ATTACHMENT_PROVIDER,
  WF_COMMENT_PROVIDER, WF_WI_FORWARD, SWF_WI_FORWARD_AGENTS_GET), work item visualization
  (SWFVISU), dynamic user attributes (SWF_USER_ATTR_DEF, SWF_USER_ATTR_CUST), multiple
  origin composition, Flexible Workflow scenario definition and artifacts, push
  notifications (SWF_PUSH_NOTIF1), Responsibility Management teams and responsibilities for
  agent determination, SAP Build Process Automation, and SAP's own strategy and migration
  decision trees for choosing between ABAP Platform Workflow, SAP Build Process Automation
  and SAP BPM.
  Use for My Inbox setup and troubleshooting, task provider configuration, Task Gateway,
  Fiori-side workflow questions, and "which workflow tool should we use / how do we migrate"
  decisions. For the workflow engine itself — Workflow Builder, tasks, BOR, events, agent
  rules, runtime administration — use the sap-wf skill instead.
license: proprietary
metadata:
  version: "1.0.0"
  last_verified: "2026-08-05"
  source_type: "SAP Learning course"
  course_id: "BIT602"
  course_release: "1"
  content_updated: "2026-03-03"
  component: "BC-BMT-WFM"
  source: "https://learning.sap.com/courses/sap-workflow-overview-basics-strategy-and-extensibility"
  source_dir: ".claude/skills/sap-wf-training/references"
  topic_count: 24
  image_count: 288
  companion_skill: "sap-wf"
---

# SAP Workflow Training (BIT602) — Full Reference

## CRITICAL INSTRUCTION

**For any specific procedure, transaction, BAdI or setting: READ the lesson file directly using the Read tool.**
Do NOT rely on training memory — the lesson files at the path below are the authoritative source.

```
Base path: .claude/skills/sap-wf-training/references/
```

One file per lesson; a lesson's topics appear as `##` sections inside it. Screenshots live in
`references/images/` and are linked inline as `![...](images/...)`.

## What this skill is, and what it is not

This is **SAP training material**, not product documentation. Two consequences:

1. **It is not pinned to a release.** The course teaches across SAP S/4HANA on premise, private
   cloud and public cloud, and still documents SAP NetWeaver BPM as a task provider. Where it
   states a version, quote it; otherwise do not assert release-specific behaviour from here.
2. **It interprets and recommends.** Statements like "SAP Task Center is recommended as the one
   workflow inbox if you use SAP cloud solutions" are SAP's guidance, not a specification.
   Attribute them as such.

**For the workflow engine itself, use the `sap-wf` skill** — it carries the SAP Business
Workflow product documentation for S/4HANA 2025 FPS01 (doc version 202510.001) and is the
authoritative source for the Workflow Builder, tasks and containers, the BOR, events and
linkages, agent-determination rules, and runtime administration.

| Question is about | Skill |
|---|---|
| Workflow Builder, step types, tasks, binding, BOR, events, agent rules, SWU3/SWI1/SWUD | **sap-wf** |
| My Inbox setup, task providers, Task Gateway, Fiori roles and catalogs, My Inbox BAdIs | **sap-wf-training** (here) |
| Flexible Workflow — how to configure a scenario as a developer | **sap-wf** (`650`–`686`) |
| Flexible Workflow — concepts, building blocks, walkthrough with screenshots | **sap-wf-training** (`13`–`18`) |
| Which workflow tool to choose, how to migrate existing workflows | **sap-wf-training** (`23`, `24`) |

---

## Quick Answers

### My Inbox installation — the three steps

From `03-installing-and-setting-up-the-my-inbox-app.md`:

1. Activate the **`TASKPROCESSING`** OData service (version **2**) in transaction **`/IWFND/MAINT_SERVICE`** on the Gateway system — *Add Service* → system alias → *Get Services* → *Add Selected Services*, saving under a customer name such as `ZTASKPROCESSING`.
2. Activate the **My Inbox** SAPUI5 application in **`SICF`** on the front-end server.
3. Enable My Inbox access in the SAP Fiori launchpad.

Prerequisite: the landscape must already be set up for SAP Fiori. Required SAP Notes are listed in the Release Information Note for My Inbox (**2106212**).

### My Inbox BAdIs

| BAdI | Purpose |
|---|---|
| `/IWWRK/ES_WF_WI_BEFORE_UPD_IB` (enhancement spot) | Task outcome / decision handling — the main extension point |
| `WF_TASK_SUPPORT` | Actions and displayed information (since ECC) |
| `WF_ATTACHMENT_PROVIDER` | Attachments (since 1809) |
| `WF_COMMENT_PROVIDER` | Comments (ABAP Platform Cloud 2102) |
| `WF_WI_FORWARD` | Filter forwarding; newer variant `SWF_WI_FORWARD_AGENTS_GET` (ABAP Platform Cloud 2105) |

Full procedure with screenshots in `10-implementing-badis.md`, including the `/NSE18` walkthrough.

### Architecture in one line

My Inbox = a front-end UI component + a **Task Gateway** exposing the `TASKPROCESSING` OData
service (`/IWPGW/TASKPROCESSING`), aggregating any back end that has tasks. SAP ships
connectors for SAP Business Workflow (BWF), SAP NetWeaver BPM and SAP BTP Workflow Capability;
anything else needs a custom task provider.

### Two answers that live only in a diagram

`23` and `24` are almost empty as text — the content is the figure. **View the image**, do not
answer from the surrounding sentences:

- `23-...-img1.png` — when to use ABAP Platform Workflow vs SAP Build Process Automation vs SAP BPM
- `24-...-img1.png` — the migration decision tree for existing custom workflows

---

## Topic → Lesson File Index

### Orientation — workflow at SAP and the Fiori layer

| Topic | Lesson File |
|---|---|
| What workflow means at SAP, the product landscape, `SWU3`, `SWF_SYSTEM_STATUS` | `01-explaining-workflow-at-sap-and-in-sap-s-4hana.md` |
| SAP Fiori foundations — launchpad, tiles, catalogs, groups, spaces | `02-using-sap-fiori.md` |

### My Inbox — install, connect, configure (the largest unit)

| Topic | Lesson File |
|---|---|
| **Install and set up My Inbox** — OData service, SICF, launchpad | `03-installing-and-setting-up-the-my-inbox-app.md` |
| Access My Inbox and related apps; `PFCG` roles for Fiori (`SAP_BASIS_BC_EXT_RSM`) | `04-accessing-my-inbox-and-further-apps.md` |
| Add a **SAP Business Workflow** system as a task provider (embedded) | `05-adding-a-bwf-system-as-a-task-provider.md` |
| Add a **SAP NetWeaver BPM** system as a task provider | `06-adding-a-sap-bpm-system-as-a-task-provider.md` |
| Gateway scenario and catalogs (`SPRO`, `PFCG`) | `07-defining-the-gateway-scenario-and-catalogs.md` |
| The Task Gateway service — `/IWPGW/TASKPROCESSING` | `08-using-the-task-gateway-service.md` |
| Further settings — custom actions, task type display names, which workflows appear in My Inbox, **multiple origin composition**, fault tolerance | `09-performing-further-settings.md` |
| **Implementing BAdIs** — task outcomes, tile, the `/NSE18` walkthrough | `10-implementing-badis.md` |
| Work item visualization in My Inbox (`SWFVISU`, NWBC) | `11-explaining-the-work-item-visualization-in-the-my-inbox-app.md` |
| Dynamic attributes — `SWF_USER_ATTR`, `SWF_USER_ATTR_DEF`, `SWF_USER_ATTR_CUST` | `12-creating-dynamic-attributes-for-swf-user-attr.md` |

### Flexible Workflow — concepts and walkthroughs

| Topic | Lesson File |
|---|---|
| Flexible Workflow explained end to end — prerequisites, scenario definition, scenario objects, artifact definition, conditions, how to create a workflow (44KB, the biggest lesson) | `13-explaining-flexible-workflow.md` |
| Create and use a workflow scenario | `14-using-a-workflow-scenario.md` |
| Fiori apps and building blocks for Flexible Workflow | `15-explaining-sap-fiori-applications-and-building-blocks-for-fl.md` |
| Push notifications for the launchpad (`SWF_PUSH_NOTIF1`) | `16-creating-push-notifications-for-the-sap-fiori-launchpad.md` |
| Workflow in SAP S/4HANA Cloud (public edition) | `17-explaining-sap-s-4hana-cloud-workflow.md` |
| **Responsibility Management** — teams and responsibilities for agent determination | `18-explaining-responsibility-management.md` |

### SAP Build Process Automation

| Topic | Lesson File |
|---|---|
| What SAP Build Process Automation is | `19-introducing-sap-build-process-automation.md` |
| Workflow capability of SAP BTP for application development | `20-using-workflow-capability-of-sap-btp-for-workflow-applicatio.md` |
| Integration between Build Process Automation and S/4HANA / SAP ECC | `21-explaining-integration-between-sap-build-process-automation.md` |
| Monitoring ABAP workflows in Process Visibility | `22-monitoring-of-abap-workflows-in-process-visibility.md` |

### Strategy & migration — read the figures

| Topic | Lesson File |
|---|---|
| Which tool for which purpose — ABAP Platform Workflow / Build Process Automation / BPM | `23-discussing-strategy-recommendations-for-enterprise-workflow.md` (**answer is in the image**) |
| Migration decision tree for existing custom workflows | `24-discussing-migration-options-for-existing-workflows.md` (**answer is in the image**) |

---

## Answering Rules

1. Never answer a procedural question from memory — open the lesson file.
2. Quote transactions, service names, BAdI names and enhancement spots exactly as written.
3. Mark SAP's recommendations as recommendations, not requirements.
4. Do not state release-specific behaviour from this source unless the lesson names the release. When the question is really about the workflow engine, hand off to **sap-wf**, which is pinned to S/4HANA 2025 FPS01.
5. For `23` and `24`, view the image — the surrounding text says nothing.
6. Some lessons reference course exercises against a training system (for example the ZME system in `10-implementing-badis.md`). Those system names are course scaffolding, not something to reproduce in a customer landscape.
7. If the answer is not in the references, say so — do not fill the gap with training memory.

---

## Related Skills

- **sap-wf** — the companion skill: SAP Business Workflow product documentation for S/4HANA 2025 FPS01. Authoritative for the engine; use it whenever the question is about the Workflow Builder, tasks, containers, BOR, events, agent rules or runtime administration.
- **sap-abap** — implementing the BAdIs and task providers this course describes
- **sapui5**, **sap-fiori-tools** — extending My Inbox and other workflow Fiori apps
- **sap-btp-connectivity** — destinations and Cloud Connector behind the BTP integration lessons
