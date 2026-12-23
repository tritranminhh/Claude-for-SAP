# Processing Status Changes in Isolation Certificate Templates
Source: SAP S/4HANA 2025 FPS01 – PM-WCM

The following status changes are possible with an isolation certificate template:

 Note

Ensure that you have the appropriate authorization to perform these tasks\. For more information, see [Authorization Objects](09-authorization-objects-and-business-roles.md) [and Business Roles](09-authorization-objects-and-business-roles.md)\.

- *Cancel Isolation Certificate Template*: You can cancel an isolation certificate template when it is no longer required\. Select Cancel from the Change Status drop\-down list\. Record your reason in the Add Reason for Cancellation box\. The system status is changed to REJC \(Rejected\) and no further update, except the deletion of the template, is allowed\.
- *Mark a Template for Deletion*: To mark an isolation certificate template for deletion, select Set Deletion Flag\. No more updates are possible once the deletion flag has been set for a template\. On changing the status, the processing status is changed to Marked for Deletion and the system status is changed to DLFL \(Deletion Flag\)\.

To activate an isolation certificate template that has been marked for deletion, go to the template and choose Reset Deletion Flag from the header\. You can perform this in *Edit *mode and *Display *mode\.

 Note

You can delete an isolation certificate template with the system status CRTE \(Created\), REJC \(Rejected\), or CLSD \(Closed\)\.
