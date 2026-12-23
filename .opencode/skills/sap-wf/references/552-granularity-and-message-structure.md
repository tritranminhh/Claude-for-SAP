# Granularity and Message Structure
Source: https://help.sap.com/docs/ABAP_PLATFORM_NEW/a602ff71a47c441bb3000504ec938fea/4f3bfc3a5cc018c8e10000000a42189e.html?locale=en-US&version=202510.001

## Use

The following tables explain the various different granularities for e-mail and SMS messages and the resulting structure of the messages:

|  |  |  |
| --- | --- | --- |
| **Granularity** | **Description** | **Message Structure** |
| One message per notification | The user receives a separate message for each work item | - Work item description - Explanatory text - Links or attachments for executing work item functions |
| One message per category | User receives just one message for all work items of a category | General text that tells the user that they have one or more notifications for a particular category. The message does not contain any information about the individual work items. |
| One message contains multiple notifications | User receives a collective message that contains all notifications. | For each work item:   - Work item description - Explanatory text - Links for executing work item functions |

|  |  |  |
| --- | --- | --- |
| **Granularity** | **Description** | **Message content** |
| One message per notification | The user receives a separate message for each work item | - Work item short text - System and client |
| - One message per category - One message contains multiple notifications | User receives just one message for all work items of a category | - General text that informs the user that they have one or more notifications for processing in their Workflow inbox. - System and client |
