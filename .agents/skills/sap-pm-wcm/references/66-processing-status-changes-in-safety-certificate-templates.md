# Processing Status Changes in Safety Certificate Templates
Source: SAP S/4HANA 2025 FPS01 – PM-WCM

The following status changes are possible with a safety certificate template:

 Note

Ensure that you have the appropriate authorization to perform these tasks\. For more information, see [Authorization Objects](09-authorization-objects-and-business-roles.md) [and Business Roles](09-authorization-objects-and-business-roles.md)\.

- *Print Safety Certificate Template*: Printing a safety certificate template is optional\. All mandatory approvals must have been issued for printing the final safety certificate template\. Select *Print Safety Certificate Template *from the Print dropdown list\. When the safety certificate template is printed, only the system status is changed \(Work Permit Printed \(PWP\)\)\.
- *Print Draft Safety Certificate Template*: You can print the draft safety certificate template any time after the template has been created\.

 Note

Ensure that you have configured the print settings in the Customizing activity Maintain Print Settings\. For more information, see [Customizing Settings](12-customizing-settings.md)\.

- *Deactivate Safety Certificate Template*: You can deactivate a safety certificate template to prevent it from further usage\. To do this, select *Deactivate Safety Certificate Template *from the Change Status dropdown list\. When the template is deactivated, the processing status changes to Suspended and the system status changes to Object Deactivated \(INAC\)\.

 Note

A deactivated safety certificate template is alive until it has been cancelled\.

- *Activate Safety Certificate Template*: You can activate a safety certificate template which has been deactivated\. Go to the deactivated template and select *Activate Safety Certificate Template *from the Change Status dropdown\.
- *Cancel Safety Certificate Template*: You can cancel a safety certificate template when it is no longer required\. Select *Cancel Safety Certificate Template *from the Change Status dropdown list\. Record your reason in the Reason for Cancellation of Safety Certificate Template box\. The system status is changed to REJC \(Rejected\) and no further update, except the deletion of the template, is allowed\.
- *Mark a Template for Deletion*: To mark a safety certificate template for deletion, select Set Deletion Flag\. No more updates are possible once the deletion flag has been set for a template\. On changing the status, the processing status is changed to Marked for Deletion and the system status is changed to DLFL \(Deletion Flag\)\.

 Note

A safety certificate template that has been marked for deletion can be archived using the archiving object

WCM\_PTW\_SC\.

To activate a safety certificate template that has been marked for deletion, go to the template and choose Reset Deletion Flag from the header\. You can perform this in *Edit *mode and *Display *mode\.

 Note

You can delete a safety certificate template with the system status CRTE \(Created\), REJC \(Rejected\), or CLSD \(Closed\)\.
