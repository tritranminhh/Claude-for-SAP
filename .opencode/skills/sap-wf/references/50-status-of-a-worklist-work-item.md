# Status of a Worklist Work Item
Source: https://help.sap.com/docs/ABAP_PLATFORM_NEW/a602ff71a47c441bb3000504ec938fea/4f2e405df0cb18c3e10000000a421937.html?locale=en-US&version=202510.001

## Use

A work queue work item can have the following statuses:

| Work item status | Description |
| --- | --- |
| **Waiting** | The work queue has been created but cannot be released yet. |
| **Ready** | The work queue work item is displayed in the Business Workplace of the recipients passed in the table `AGENTS` of the function module `SWZ_AI_CREATE`.   > **Note** > > **Note** If the work queue is to be processed via a workflow and therefore not appear as a separate work item in any Business Workplace, a non-existent user must be specified in the table when the work queue is created.   The work queue must be reserved for further processing. |
| **Reserved** | A person with release authorization has reserved the work queue. |
| **In process** | Work queue processing has begun.   - Dialog work items have been created for entries with dialog. - For entries without dialog marked accordingly, the methods have been executed directly. |
| **Completed** | All **lines** in the work queue have the status `COMPLETED` or `CANCELLED` and have reported back accordingly to the work queue.  A work queue work item that assumes this status automatically creates the event `created`. |
| **logically deleted** | Further processing of the work queue is invalid (and therefore no longer possible). |
| **Erroneous** | At least one line of the work queue has the status **error**. |
