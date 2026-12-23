# Processing Status Changes in Isolation Certificates
Source: SAP S/4HANA 2025 FPS01 – PM-WCM

The following status changes are possible with an isolation certificate:

## <a id="_Toc229173517"></a>Prerequisites

- 
	- Ensure that you have the appropriate authorization to perform these tasks\. For more information, see [Authorization](09-authorization-objects-and-business-roles.md) [Objects and Business Roles](09-authorization-objects-and-business-roles.md)\.
	- Ensure that the necessary safety precautions are implemented before closing, cancelling, or deleting the isolation certificate\.

## <a id="_Toc229173518"></a>Close Isolation Certificate

To close an isolation certificate, select Close from the Change Status drop\-down list\. Both the processing status and the system status are changed to Closed\. The record has reached the end of its life cycle and no further changes are possible\.

 Note

If you have selected the *Work Permit Closure Required for De\-isolation *checkbox in the Customizing activity Maintain Permit to Work Profile for Planning Plant, you cannot close an isolation certificate if any open work permits are assigned to it\.

## <a id="_Toc229173519"></a>Cancel Isolation Certificate

You can cancel an isolation certificate when it is no longer required\. Select Cancel from the Change Status drop\-down list\. Record your reason in the Add Reason for Cancellation box\. The system status is changed to REJC \(Rejected\) and no further update, except the deletion of the record, is allowed\.

 Note

If you have selected the *Block Closure/Cancellation/Deletion of Isolation Certificate *checkbox in the Customizing activity Maintain Permit to Work Profile for Planning Plant, you cannot cancel an isolation certificate if any open work permits are assigned to it\.

## <a id="_Toc229173520"></a>Mark for Deletion

To mark an isolation certificate for deletion, select Set Deletion Flag\. No more updates are possible once the deletion flag has been set for an isolation certificate\. On changing the status, the processing status is changed to Marked for Deletion and the system status is changed to DLFL \(Deletion Flag\)\.

 Note

You cannot mark an isolation certificate for deletion if any open work permits are assigned to it\.

To activate an isolation certificate that has been marked for deletion, go to the isolation certificate, and choose Reset Deletion Flag from the header\. You can perform this in *Edit *mode and *Display *mode\.

 Note

You can delete an isolation certificate with the system status CRTE \(Created\), REJC \(Rejected\), or CLSD \(Closed\)\.
