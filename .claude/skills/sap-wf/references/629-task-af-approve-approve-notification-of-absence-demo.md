# Task AF_approve (Approve Notification of Absence DEMO)
Source: https://help.sap.com/docs/ABAP_PLATFORM_NEW/a602ff71a47c441bb3000504ec938fea/4f410a96dd89535ce10000000a421937.html?locale=en-US&version=202510.001

##

Task for approving or rejecting notifications of absence.

- **Task:**`TS30000016`
- **Identifier:**`AF_approve`
- **Name:** **Approve Notification of Absence**

## Structure

**Referenced object method, properties**

- **Object Type:** `FORMABSENC` (**Notification of Absence**)
- **Method** `Approve` ( **Approve**)
- **Properties:** **Confirm End of Processing**

**Agent Assignment**

At runtime, this task is addressed to the superior of the leave applicant using **rule resolution**.

When customizing this task, you must therefore keep the agent assignment so general that all superiors of all applicants are possible agents of the task. Therefore, link the task **Approve notification of absence DEMO** with a job "head of department" (or similar), and also maintain the organizational plan in a such a manner that the relevant chief positions of every single organizational unit are described with this job.
