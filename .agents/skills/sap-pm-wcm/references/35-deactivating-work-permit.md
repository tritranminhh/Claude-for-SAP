# Deactivating Work Permit
Source: SAP S/4HANA 2025 FPS01 – PM-WCM

The work permit can be deactivated due to various reasons, such as:

- The specified work cannot be completed within the stipulated time limit\.
- The conditions have been changed, hence the safety measures must be re\-evaluated\.
- Occurance of emergency incidents/accidents
- Changes in the scope of work/conflict with another scope of work
- Unavailability of equipment or tools
- Weather changes
- Work activities required to be handed over

When a work permit is deactivated, the work stops immediately and the technicians leave the site after restoring the plant to safe and secure conditions\. When it is fine to resume the work, the work permit is activated again\. It is necessary to perform a re\-check and re\-validation of the work permit before the work has been restored\.

Prerequisites

- Ensure that you have the appropriate authorization to perform this task\. For more information, see [Authorization Objects](09-authorization-objects-and-business-roles.md) [and Business Roles](09-authorization-objects-and-business-roles.md)\.

Work Permit Deactivation

If the work is not complete on the issued work permit or the work has been halted for some unexpected reasons, the work permit can be returned and deactivated\. To do this, select Return and Deactivate Work Permit from the Change Status dropdown list\. To deactivate a work permit that has not yet been issued, select Deactivate Work Permit\. When the work permit is deactivated, the processing status is changed to Suspended and the system status is changed to Object Deactivated \(INAC\)\.

 Note

A deactivated work permit is alive until it is cancelled\.

Work Permit Reactivation

Depending on the life cycle status, you can either activate or activate and move the work permit directly to its next status\. The following scenarios are possible:

- If the work permit has been deactivated upon its return from the work site, you can directly activate and hand it out again using Activate and Hand Out Work Permit\.
- If the work permit has been deactivated before it is issued, you can issue the work permit by choosing Activate and Handout Work Permit\.
- If the work permit has been deactivated before it is printed, you can issue the work permit by choosing Activate Work Permit\.
