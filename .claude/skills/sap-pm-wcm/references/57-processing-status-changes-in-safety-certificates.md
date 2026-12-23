# Processing Status Changes in Safety Certificates
Source: SAP S/4HANA 2025 FPS01 – PM-WCM

The following status changes are possible with a safety certificate:

Prerequisites

- Ensure that you have the appropriate authorization to perform these tasks\. For more information, see [Authorization](09-authorization-objects-and-business-roles.md) [Objects and Business Roles](09-authorization-objects-and-business-roles.md)\.
- Ensure that the necessary safety precautions are implemented before closing, cancelling, or deleting the safety certificate\.

*Close Safety Certificate*: To close a safety certificate, select Close Safety Certificate from the Change Status dropdown list\. Both the processing status and the system status are changed to Closed\. The record has reached the end of its life cycle and no further changes are possible\.

 Note

If you have selected the *Block Closure/Cancellation/Deletion of Safety Certificate *checkbox in the Customizing activity Maintain Permit to Work Profile for Planning Plant, you cannot close a safety certificate if any open work permits are assigned to it\.

*Deactivate Safety Certificate*: You can deactivate a safety certificate to prevent it from further usage\. To do this, select Deactivate Safety Certificate from the Change Status dropdown list\. When the safety certificate is deactivated, the processing status changes to Suspended and the system status changes to Object Deactivated \(INAC\)\.

 Note

A deactivated safety certificate is alive until it is cancelled\.

*Activate Safety Certificate*: You can activate a safety certificate that has been deactivated\. Go to the deactivated template and select Activate Safety Certificate from the Change Status dropdown list\.

*Cancel Safety Certificate*: You can cancel a safety certificate when it is no longer required\. Select Cancel Safety Certificate from the Change Status dropdown list\. Record your reason in the Reason for Cancellation of Safety Certificate box\. The system status is changed to REJC \(Rejected\) and no further update, except the deletion of the record, is allowed\.

 Note

If you have selected the *Block Closure/Cancellation/Deletion of Safety Certificate *checkbox in the Customizing activity Maintain Permit to Work Profile for Planning Plant, you cannot cancel a safety certificate if any open work permits are assigned to it\.

*Mark for Deletion*: To mark a safety certificate for deletion, select Set Deletion Flag\. No more updates are possible once the deletion flag has been set for a safety certificate\. On changing the status, the processing status is changed to Marked for Deletion and the system status is changed to DLFL \(Deletion Flag\)\.

 Note

If you have selected the *Block Closure/Cancellation/Deletion of Safety Certificate *checkbox in the Customizing activity Maintain Permit to Work Profile for Planning Plant, you cannot mark a safety certificate for deletion if any open work permits are assigned to it\.

 Note

A safety certificate that has been marked for deletion can be archived using the archiving object WCM\_PTW\_SC\.

To activate a safety certificate that has been marked for deletion, go to the safety certificate, and choose Reset Deletion Flag from the header\. You can perform this in *Edit *mode and *Display *mode\.

 Note

You can delete a safety certificate with the system status CRTE \(Created\), REJC \(Rejected\), or CLSD \(Closed\)\.
