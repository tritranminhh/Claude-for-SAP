# Outcomes Tab Page
Source: https://help.sap.com/docs/ABAP_PLATFORM_NEW/a602ff71a47c441bb3000504ec938fea/4f312746925e553fe10000000a421937.html?locale=en-US&version=202510.001

## Use

The specifications you make on this tab page determine the outcomes of the step for which you want to model a reaction. The outcomes entered on the tab page
**Decision** for the decision options are only displayed here. If reactions to missed deadlines are modeled, the outcomes defined for the relevant missed deadline are only displayed here.

## Features

On this tab page you can only activate the outcome
**Processing obsolete**. All other outcomes are determined by the system and activated automatically.

The following table shows all possible outcomes:

|  |  |  |
| --- | --- | --- |
| **The outcome is** | **The outcome exists if...** | **Notes and comments** |
| Decision option | You created options on the tab page **Decision**. | These outcomes cannot be deactivated. To remove them, you must delete the decision option. |
| **Processing obsolete** | The work item can be set to obsolete using a step of the type **process control**. | The steps defined after this outcome are executed.  This outcome should only be activated if a step is contained in the modeled reaction to a missed deadline that sets the work item of this step as obsolete. |
| **Requested end**  **Duration**  **Latest start** | The relevant deadline monitoring is activated and a modeled reaction required. | Within these branches, you can model a **process control** step that sets the work item of this step to obsolete.  You cannot deactivate these outcomes. |
| **Condition for the 'complete work item' is true.** | A condition for **Complete work item** is entered on the **Conditions** tab page. | If this outcome is displayed, it is always active. |

If the indicator
**Not in the workflow log** is set for an outcome, all steps of this branch that are connected to the outcome are not displayed in the
[graphical workflow log](70-graphical-workflow-log.md). Further steps are only displayed if this branch is joined with another branch again that is to be displayed.

## Activities

You activate the outcomes that you want to actually transfer into the workflow definition. Select
in the corresponding line.

Active outcomes are marked with
and have a modeling branch in the workflow definition.

> **Caution**
>
> If you deactivate an active outcome, the whole of the associated branch is deleted.

For more information about an outcome, select it, and choose
**Detail** in the context menu.
