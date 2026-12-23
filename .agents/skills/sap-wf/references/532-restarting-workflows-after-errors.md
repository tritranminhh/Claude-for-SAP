# Restarting Workflows After Errors
Source: https://help.sap.com/docs/ABAP_PLATFORM_NEW/a602ff71a47c441bb3000504ec938fea/4f2564418bfb18c4e10000000a421937.html?locale=en-US&version=202510.001

## Use

This report can be used to display a list of workflows with errors for a particular selection period, and then restart them.

All workflows can be directly continued using the
**restart immediately** flag.

## Features

Using a selection screen, you can generate a list of workflow work items. The following functions are available in the list:

|  |  |
| --- | --- |
|  | The selected workflow is restarted. If a dialog or background work item of the workflow has error status, the system restarts it. If no such work item exists, the system tries to recreate the next work item. |
|  | You use this function to take you to the [work item display](64-work-item-display-standard-view.md) of the selected work item. |
|  | This function takes you to the [workflow log](68-workflow-log-standard-view.md). |
|  | You use this function to [display the work item container](589-displaying-the-work-item-container.md). |
|  | This function takes you to the display of the underlying task of the work item. |

For more information on the other functions, see
SAP List Viewer.

## Activities

You can access this function by choosing
**Tools** → **Business Workflow** → **Administration** → **Workflow Runtime** → **Workflow Restart After Error**.
