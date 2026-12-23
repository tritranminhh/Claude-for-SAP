# Processing Status Changes in Work Permit Templates
Source: SAP S/4HANA 2025 FPS01 – PM-WCM

The following status changes are possible with the work permit template:

 Note

Ensure that you have the appropriate authorization to perform these tasks\. For more information, see [Authorization Objects](09-authorization-objects-and-business-roles.md) [and Business Roles](09-authorization-objects-and-business-roles.md)\.

- *Print Work Permit Template*: Printing a work permit template is optional\. All mandatory approvals must have been issued for printing the final template\. Select Print Work Permit Template from the Print dropdown list\. When the work permit template is printed, only the system status is changed \(Work permit printed \(PWP\)\)\.
- *Print Draft Work Permit Template*: You can print the draft work permit template any time after the template has been created\.

 Note

Ensure that you have configured the print settings in the Customizing activity Maintain Print Settings\. For more information, see [Customizing Settings](12-customizing-settings.md)\.

- *Close Work Permit Template*: A work permit template can be closed when its goal has been completed\. To close a template, select Close Work Permit Template from the Change Status dropdown list\. The template moves to the closed state and both the processing status and the system status are changed to Closed\. The template has reached the end of its life cycle and no further changes are possible\.
- *Deactivate Work Permit Template*: A template is deactivated to prevent it from further usage\. To do this, select Deactivate Work Permit Template from the Change Status dropdown list\. When the template is deactivated, the processing status changes to Suspended and the system status changes to Object Deactivated \(INAC\)\.

 Note

A deactivated work permit template is alive until it has been cancelled\.

- *Activate Work Permit Template*: You can activate a template which has been deactivated\. Go to the deactivated template and select Activate Work Permit Template from the Change Status dropdown\.
- *Cancel Work Permit Template*: A template can be cancelled when it is no longer required\. Select Cancel Work Permit Template from the Change Status dropdown list\. Record your reason in the Reason for Cancellation of Work Permit Template box\. The system status is changed to REJC \(Rejected\) and no further update, except the deletion of the template, is allowed\.
- *Mark a Template for Deletion*: You can mark a work permit template for deletion using the Set Deletion Flag\. No more updates are possible once the deletion flag has been set for a template\. On changing the status, the processing status is changed to Marked for Deletion and the system status is changed to DLFL \(Deletion Flag\)\.

 Note

A work permit template that has been marked for deletion can be archived using the archiving object WCM\_PTW\.

To activate a template that has been marked for deletion, go to the template and choose Reset Deletion Flag from the header\. You can perform this in *Edit *mode and *Display *mode\.

 Note

You can delete a template in create, cancelled, or closed status\.
