# Setting Work Items to Done
Source: https://help.sap.com/docs/ABAP_PLATFORM_NEW/a602ff71a47c441bb3000504ec938fea/4f294e7a82d7559fe10000000a42189e.html?locale=en-US&version=202510.001

## Use

This function is used by the recipient of a work item to confirm explicitly that processing of this work item has been completed. As long as explicit confirmation has not been provided, the work item has executed status and can be
**executed** again or forwarded.

> **Note**
>
> The status of the work item changes from
> **executed** → **completed**.

## Prerequisites

This function is only possible on a work item if a setting was made in the definition of the associated single-step task stating that the end of processing must be confirmed explicitly.

## Activities

You use this Business Workplace function if the status of the work item has been changed to
**executed** by a terminating event.

In general, however, the work item is not set to
**done** via the Business Workplace. This function is usually provided as a dialog box directly after a work item has been processed.

Missed deadline work items must always be confirmed explicitly. After execution, they remain in the status
**in process** until they are set to set
**to done**.

You can access this function in the
[Business Workplace](35-business-workplace-workflow-functions.md) by choosing
.
