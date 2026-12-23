# Marking Work Permit for Deletion
Source: SAP S/4HANA 2025 FPS01 – PM-WCM

## <a id="_Toc229173401"></a>Context

You can mark a work permit for deletion using the Set Deletion Flag\. Once the deletion flag is set, no further changes are possible to the work permit\.

Prerequisites

 Ensure that you have the appropriate authorization to perform this task\. For more inforation, see [Authorization Objects and](09-authorization-objects-and-business-roles.md) [Business Roles](09-authorization-objects-and-business-roles.md)\.

## <a id="_Toc229173402"></a>Procedure

1. Select Set Deletion Flag from the Change Status dropdown list\.
2. Confirm the message for deletion\.

## <a id="_Toc229173403"></a>Results

When a work permit is set for deletion, the processing status changes to Marked for Deletion and the system status changes to

DLFL \(Deletion Flag\)\.

 Note

A work permit that has been marked for deletion can be archived using the archiving object WCM\_PTW\.

If you want to reset the deletion flag and re\-activate a deleted work permit, choose Reset Deletion Flag from the header of the work permit\. You can perform this action in *Edit *mode and *Display *mode\.

 Note

You can mark a work permit for deletion in create, cancelled, or closed status\.
