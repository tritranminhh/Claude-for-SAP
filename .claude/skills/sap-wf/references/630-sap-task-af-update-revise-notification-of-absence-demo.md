# SAP Task AF_update (Revise Notification of Absence DEMO)
Source: https://help.sap.com/docs/ABAP_PLATFORM_NEW/a602ff71a47c441bb3000504ec938fea/4f41e30add89535fe10000000a421937.html?locale=en-US&version=202510.001

##

Task for revising a notification of absence.

- **Standard Task**: `TS30000017`
- **Abbreviation**: `AF_update`
- **Name**: **Change notification of absence DEMO**

## Structure

**Referenced object method, properties**

- **Object Type**: `FORMABSENC` (notification of absence)
- **Method**: `Update` (**change**)

**Agent assignment**

At runtime, this task is executed by the leave applicant. Since this could be any employee, the task must be classified as a general task in Customizing.
