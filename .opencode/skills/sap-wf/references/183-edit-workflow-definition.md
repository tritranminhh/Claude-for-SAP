# Edit Workflow Definition
Source: https://help.sap.com/docs/ABAP_PLATFORM_NEW/a602ff71a47c441bb3000504ec938fea/4f33753a34b72e4fe10000000a42189e.html?locale=en-US&version=202510.001

## Use

You can use the following functions to edit a Workflow definition in the Workflow Builder.

## Features

**Drag and Drop**

You can use Drag&Drop to create a new step. To do so, drag the required step from the object area tray
**Step types** (in the
**Object** screen area) to a step/
outcome or to the navigation area. The new step is inserted according to the
[positioning rules](150-positioning-rules-for-new-steps.md). In the process, the cursor changes into the Drag&Drop icon for either
**permitted** or
**not permitted**.

**Double click**

Double-clicking on the various steps and outcomes in the workflow area has different effects:

|  |  |
| --- | --- |
| **Double click on** | **Result** |
| An undefined step or its outcome | A new step is inserted. |
| A step of any other type | The step definition is opened |
| Outcome | The description of the outcome can be processed and, depending on the outcome type, additional information is displayed for the outcome. |

If you have selected a step or an outcome in the workflow area, double-clicking on a task in the task area will transfer it into the workflow definition as an activity in accordance with the
[positioning rules](150-positioning-rules-for-new-steps.md).

**Align**

This function can be used to reformat the layout in the workflow area. Choose
.

**Menu Functions**

The following functions are located in the
**Extras** menu in the Workflow Builder.

- Workflows of this definition

  The system calls
  [Work Item Selection](609-work-item-selection.md). The ID of the current workflow is already entered as a default setting. Define the search period.
- Diagnosis

  Provides functions for error analysis.
- Transport
  [Transport Organizer](https://help.sap.com/docs/ABAP_PLATFORM_NEW/a602ff71a47c441bb3000504ec938fea/5738dd4e4eb711d182bf0000e829fbfe.html?locale=en-US&version=202510.001)

  Transport
  **Synchronize runtime buffer**

  Synchronizes the runtime buffer for workflow data so that it contains up-to-date data from the relevant definition tables. If you have changed a Workflow and the change has not taken effect at runtime, it may be because the runtime buffer needs refreshing.
- Translation

  Here you can translate all language-dependent texts that appear in the workflow definition:

  - The names of steps and outcomes
  - Decision texts and titles
  - Names of container elements

  You must choose
  **Compare texts with transport version** if the texts translated in the translation transaction are also to be available in this SAP System (see also:
  [Transaction SE63](https://help.sap.com/docs/ABAP_PLATFORM_NEW/a602ff71a47c441bb3000504ec938fea/46e52cb0bf0e30c1e10000000a11466f.html?locale=en-US&version=202510.001)). As standard, the translated texts are only transported to the subsequent systems.

  In the translation transaction SE63 you can access the texts using the transport objects:

  - R3TR PDWS for workflow template
  - R3TR PDTG for task groups
  - R3TR PDTS for tasks. To translate the relevant task, enter its number (without WS).
- Ad hoc functions

  You can use this to change the workflow type to
  **ad hoc**. For more information, see
  [Ad Hoc Workflow](91-ad-hoc-workflow.md).
- Special features

  You correct the
  **container structure** or
  **block structure** if the system points out problems.

  The
  **definition time** and
  **runtime structure** shows the underlying table entries for the processed workflow definition or runtime version. If you contact SAP about any errors that may have occurred, we recommend you have this information available.

  The
  **node definition** contains technical specifications for the selected node.
- [Options](181-workflow-builder-options.md)

  The following functions are located in the
  **Environment** menu in the Workflow Builder.
- [Business Workplace](35-business-workplace-workflow-functions.md)
- [Create an Event](495-creation-of-events-for-test-purposes.md)
- **Development** → **Development** and then
  [Class Builder](https://help.sap.com/docs/ABAP_PLATFORM_NEW/a602ff71a47c441bb3000504ec938fea/cac035baa6c611d1b4790000e8a52bed.html?locale=en-US&version=202510.001)
- **Development** → **Development** and then
  [Business Object Builder](351-business-object-builder.md)

In the
**Goto** menu of the Workflow Builder you will find:

- Call workflow configuration

  This enables you to display the configuration of the workflow definition that is currently loaded. For more information, see
  [Workflow Configuration](325-workflow-configuration.md).

In the
**Graphic** menu of the Workflow Builder you will find:

- Complete view

  Changes the proportions so that the whole Workflow is displayed.
- Zoom in

  The graphical representation of the Workflow is made bigger.
- Zoom out

  The graphical representation of the Workflow is made smaller.
- Center on selected step

  The graphical representation of the Workflow is centered on the selected step.
- Workflow log preview

  Navigates to a preview of the
  [graphical Workflow log](70-graphical-workflow-log.md). Steps for which
  **Not in workflow log** is selected, are not displayed in the log.
