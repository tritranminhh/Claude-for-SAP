# Submitting Work Permit for Approval
Source: SAP S/4HANA 2025 FPS01 – PM-WCM

Once you have added the required information and validated the details, the work permit must be reviewed and approved by authorized personnel from the operations and maintenance teams\. By changing the status to Submit for Approval, the work permit is routed to the approval types \(approvers\) added on the Approvals tab\. After the work permit has been submitted for approval, it becomes read\-only\. The processing status changes to Prepared for Approval and the system status changes to PREP \(Prepared\)\.

The approvers will review the work permit to ensure that the data entered is accurate\. If the work permit requires correction or additional information, it can be revoked and be resubmitted later once the information has been documented correctly\.

 Note

Ensure that you have the appropriate authorization to perform the tasks mentioned below\. For more information, see [Authorization Objects and Business Roles](09-authorization-objects-and-business-roles.md)\.

Issuing Approvals

The approvers review the work permit and approve it if the information is found to be accurate and it can be proceeded to execution\. The Approve button is enabled for those approvals for which the approver has authorization\. Mandatory approvals can be issued only in the sequence in which they have been assigned in the Customizing settings\. This means that the second approval request will be enabled only after the first approval request has been approved\.

 Note

If two or more mandatory approval types are displayed in a sequence, only the first mandatory approval type is enabled at a time\. The subsequent mandatory approval type is enabled only after the previous one is approved\. However, if a mandatory approval type is followed by an optional approval type \(or vice versa\), both the approval types are enabled at the same time\. This is only applicable if you have maintained a hierarchy sequence for the approval types\.

An approver can add remarks or comments while issuing the approval and the *Approval History *is updated\. Once the approval has been issued, the Revoke button is enabled, which the approver can use if he/she wants to withdraw the permission for the job execution\.

If a work permit has mandatory and optional approvals assigned, the processing status changes to Partially Approved on receiving all the mandatory approvals, and Fully Approved on receiving all the mandatory and the optional approvals\.

Revoking Approval

An approver can withdraw the approval after it has been issued\. Choose the Revoke button and add the reason why the approval has been revoked\. The *Approval History *records the details\. The Revoke action can be performed in the reverse sequential order in which the approvals have been issued\. The Approve button reappears once an approval is revoked\.

 Note

While revoking the approvals, the subsequent mandatory and the optional approval types are enabled together, however two or more mandatory approval types in a row are enabled only after its preceding mandatory approval type is revoked\.

No Approval Required

If there is no approval type assigned for your planning plant and the work permit type, the Approvals tab will be empty\. In that case, no approval is required for the work permit to proceed to the next phase\. When the work permit is submitted for approval, the processing status changes to No Approval Required\.
