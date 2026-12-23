# Processing Status of Work Permit
Source: SAP S/4HANA 2025 FPS01 – PM-WCM

This section describes the processing statuses that apply to work permits, which follow specific lifecycle phases\. The following table describes the various processing statuses in their sequential order\.

| Processing Status | Description | System Status |
|---|---|---|
| Planning and Preparation | When the work permit is created, the processing status changes to *Planning and Preparation*\. | CRTE \(Created\), CHNG \(Change Mode\) |
| Prepared for Approval | When the work permit is submitted for approval, the processing status changes to *Prepared for Approval*\. Note: If you revoke the work permit after its submission, the processing status changes back to *Planning and Preparation*\. | PREP \(Prepared\) |
| Approval in Progress | When the work permit receives at least one approval, the processing status changes to *Approval in Progress*\. | PREP \(Prepared\) |
| Partially Approved | When the work permit has no pending mandatory approvals \(received all of them\), the processing status changes to *Partially Approved*\. | PREP \(Prepared\) |
| Fully Approved | When the work permit has no pending approvals \(neither mandatory nor optional\), the processing status changes to *Fully Approved*\. Note: If approvals are revoked any time during the approval process, the processing status changes back to *Partially Approved* or *Approval in Progress* based on which approvals \(mandatory or optional\) are revoked\. | PREP \(Prepared\) |
| No Approval Required | When the work permit is created with the work permit type that has no approvals assigned in the Customizing configuration, the processing status changes to *No Approval Required* when it has been submitted for approval\. | PREP \(Prepared\) |
| Ready for Issue | When the work permit is printed, the processing status changes to *Ready for Issue*\. | PWP \(Work Permit Printed\) |
| Testing | When the work permit record is moved to testing, the processing status changes to *Testing*\. | TENT \(Temporary entry\) |
| Live / Handed out | When the work permit record is handed out to the technician, the processing status changes to *Live / Handed out*\. The work permit needs to be printed prior to handing it out\. | WPHO \(Work Permit Handed Out\) |
| Suspended | When the work permit is deactivated, the processing status changes to *Suspended*\. Note: You can deactivate the work permit when it is prepared or printed\. An issued work permit \(WPHO\) can be deactivated directly when it is returned\. | INAC \(Object Deactivated\) |
| Closed | When the work permit is closed, the processing status changes to *Closed*\. | CLSD \(Closed\) |
| Cancelled / Rejected | When the work permit is cancelled, the processing status changes to *Cancelled / Rejected*\. Note: You can cancel the work permit any time during the process\. | REJC \(Rejected\) |
| Marked for Deletion | When the work permit is set for deletion, the processing status changes to *Marked for Deletion*\. Note: You can set the deletion flag when the work permit is in *Created*, *Cancelled / Rejected*, or *Closed* status\. You can also reset the deletion flag, if required\. | DLFL \(Deletion Flag\) |
