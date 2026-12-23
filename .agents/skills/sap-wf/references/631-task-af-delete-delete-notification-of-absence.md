# Task AF_delete (Delete Notification of Absence)
Source: https://help.sap.com/docs/ABAP_PLATFORM_NEW/a602ff71a47c441bb3000504ec938fea/4f410b17dd89535ce10000000a421937.html?locale=en-US&version=202510.001

##

Task for deleting a notification of absence.

- **Task:** `TS30000018`
- **Identifier:** `AF_delete`
- **Name:****Delete Notification of Absence**

## Structure

**Referenced object method, properties**

- **Object Type:** `FORMABSENC` (Notification of Absence)
- **Method** `Delete`
- **Properties:** **Background processing**
- **Terminating Event:** `deleted`

The underlying object method is an asynchronous method. A terminating event is therefore declared for this task.

**Agent assignment**

Agent assignment does not apply because the task runs in the background.
