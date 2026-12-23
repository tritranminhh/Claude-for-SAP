# Rejecting Execution
Source: https://help.sap.com/docs/ABAP_PLATFORM_NEW/a602ff71a47c441bb3000504ec938fea/4f2bc24b735c18c3e10000000a421937.html?locale=en-US&version=202510.001

## Use

You can use this function if you need to reject execution of a work item for business or technical reasons. This function is only available for
Dialog Work Items.

> **Note**
>
> **Example**
> The table entry to be processed already exists or the material whose master data is to be changed is no longer used.

## Prerequisites

This function is only available if the property
**processing rejectable** has been selected for the related step in the workflow definition.

## Features

Processing of the work item is terminated with the
**reject execution** function. The subsequent steps defined in the workflow definition are executed.

Do not use this function if you do
**not** want to or cannot process the work item for personal reasons (not responsible, not competent). In this case, replace a reserved work item or forward it.

## Activities

You can access this function in the
[Business Workplace](35-business-workplace-workflow-functions.md) by choosing
or the work item display (
**Work Item** → **Other Functions** → **Reject Processing**).
