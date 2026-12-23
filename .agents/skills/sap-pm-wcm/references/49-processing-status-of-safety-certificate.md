# Processing Status of Safety Certificate
Source: SAP S/4HANA 2025 FPS01 – PM-WCM

This section describes the processing statuses that apply to safety certificates, which follow specific lifecycle phases\. The following table describes the various processing statuses for safety certificates:

| Processing Status | Description | System Status |
|---|---|---|
| Planning and Preparation | When the safety certificate is created, the processing status changes to *Planning and Preparation*\. | CRTE \(Created\), CHNG \(Change Mode\) |
| Prepared for Approval | When the safety certificate is submitted for approval, the processing status changes to *Prepared for Approval*\. Note: If you revoke the safety certificate after its submission, the processing status changes back to *Planning and Preparation*\. | PREP \(Prepared\) |
| Approval in Progress | When the safety certificate receives at least one approval, the processing status changes to *Approval in Progress*\. | PREP \(Prepared\) |
| Partially Approved | When the safety certificate has no pending mandatory approvals \(received all of them\), the processing status changes to *Partially Approved*\. | PREP \(Prepared\) |
| Fully Approved | When the safety certificate has no pending approvals \(neither mandatory nor optional\), the processing status changes to *Fully Approved*\. Note: If approvals are revoked any time during the approval process, the processing status changes back to *Partially Approved* or *Approval in Progress* based on which approvals \(mandatory or optional\) are revoked\. | PREP \(Prepared\) |
| No Approval Required | When the safety certificate is created with the safety certificate type that has no approvals assigned in the Customizing configuration, the processing status changes to *No Approval Required* when it has been submitted for approval\. | PREP \(Prepared\) |
| Certificate is printed | When the safety certificate is printed, the processing status changes to *Ready for Issue*\. | PWP \(Work Permit Printed\) |
| Suspended | When the safety certificate is deactivated, the processing status changes to *Suspended*\. Note: You can deactivate the safety certificate when it is prepared or printed\. An issued work permit \(WPHO\) can be deactivated directly when it is returned\. | INAC \(Object Deactivated\) |
| Closed | When the safety certificate is closed, the processing status changes to *Closed*\. | CLSD \(Closed\) |
| Cancelled / Rejected | When the safety certificate is cancelled, the processing status changes to *Cancelled / Rejected*\. Note: You can cancel the safety certificate any time during the process\. | REJC \(Rejected\) |
| Marked for Deletion | When the safety certificate is set for deletion, the processing status changes to *Marked for Deletion*\. Note: You can set the deletion flag when the safety certificate is in *Created*, *Cancelled / Rejected*, or *Closed* status\. You can also reset the deletion flag, if required\. | DLFL \(Deletion Flag\) |
