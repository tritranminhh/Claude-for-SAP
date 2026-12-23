# Forwarding Work Items
Source: https://help.sap.com/docs/ABAP_PLATFORM_NEW/a602ff71a47c441bb3000504ec938fea/4f2b362dba2018c6e10000000a421937.html?locale=en-US&version=202510.001

## Use

Forwarding passes a work item on to another user for execution.

## Integration

The range of users to whom a work item can be forwarded is determined from the task definition as follows:

|  |  |
| --- | --- |
| **Task definition:** |  |
| Task is a general task | Work item may be forwarded to multiple users. |
| The indicator **General Forwarding Allowed** is set for the task | Work item may be forwarded to multiple users. |
| The indicator **General Forwarding not Allowed** is set for the task | Work item may only be forwarded to the possible agents of the task. |
| The indicator **Forwarding not Allowed** is set for the task | Work item may not be forwarded. |

## Features

The user has the following search options to select the new recipient:

- The F4 input help can be used to determine the new recipient by performing a generic search for name components.
- The structure search can be used to determine the new recipient using the graphical display of the organizational plan.

  > **Note**
  >
  > The new recipient does not have to be an actual user. It is also possible that the work item is forwarded to an organizational unit or a job.

## Activities

You can access this function in the [Business Workplace](35-business-workplace-workflow-functions.md) by choosing.
