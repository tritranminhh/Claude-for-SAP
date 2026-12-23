# Submitting Safety Certificate for Approval
Source: SAP S/4HANA 2025 FPS01 – PM-WCM

Once you have added the required information and validated the details, the safety certificate must be reviewed and approved by authorized personnel from the relevant departments\. By changing the status to Submit for Approval, the safety certificate is routed to the approval types \(approvers\) added on the Approvals tab\. After the safety certificate has been submitted for approval, it becomes read\-only\. The processing status changes to Prepared for Approval and the system status changes to PREP \(Prepared\)\.

 Note

Typically, a safety certificate is submitted for approval when it is mandated by an associated work permit\. Depending on the settings in the Customizing activity Assign Approval Types \(*Safety Certificate*\), the approval process in the safety certificate becomes mandatory for the processing \(printing, handing out\) of the work permit\.

The approvers review the safety certificate to ensure that the data entered is accurate\. If the safety certificate requires correction or additional information, it can be revoked and resubmitted once the information has been documented correctly\.

 Note

Ensure that you have the appropriate authorization to perform the tasks mentioned below\. For more information, see [Authorization Objects and Business Roles](09-authorization-objects-and-business-roles.md)\.

Issuing Approvals

The approvers review the safety certificate and approve it if the information is found to be accurate\. The Approve button is enabled for those approvals for which the approver has authorization\. Mandatory approvals can be issued only in the sequence in which they have been assigned in the Customizing settings\. This means that the second approval request will be enabled only after the first approval request has been approved\.

 Note

If two or more mandatory approval types are displayed in a sequence, only the first mandatory approval type is enabled at a time\. The subsequent mandatory approval type is enabled only after the previous one has been approved\. However, if a mandatory approval type is followed by an optional approval type \(or vice versa\), both the approval types are enabled at the same time\. This is applicable only if you have maintained a hierarchy sequence for the approval types\.

An approver can add remarks or comments while issuing the approval and the *Approval History *is updated\. Once the approval has been issued, the Revoke button is enabled, which the approver can use if he/she wants to withdraw the permission for the job execution\.

If a safety certificate has mandatory and optional approvals assigned, the processing status changes to Partially Approved on receiving all the mandatory approvals, and to Fully Approved on receiving all the mandatory and the optional approvals\.

Revoking Approval

An approver can withdraw the approval after it has been issued\. Choose the Revoke button and add the reason why the approval has been revoked\. The *Approval History *records the details\. The Revoke action can be performed in the reverse sequential order in which the approvals have been issued\. The Approve button reappears once an approval is revoked\.

No Approval Required

If there is no approval type assigned for your planning plant and the safety certificate type, the Approvals tab will be empty\. In that case, no approval is required for the safety certificate to proceed to the next phase\. When the safety certificate is submitted for approval, the processing status changes to No Approval Required\.
