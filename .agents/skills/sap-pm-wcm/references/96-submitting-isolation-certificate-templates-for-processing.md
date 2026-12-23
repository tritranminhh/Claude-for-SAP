# Submitting Isolation Certificate Templates for Processing
Source: SAP S/4HANA 2025 FPS01 – PM-WCM

Once you have added the required information and validated the details, you can submit the isolation certificate template for approval\. When the status is changed to Submit for Approval , the isolation certificate template is directed to the approval types listed in the Approvals tab\. Subsequently, the template becomes read\-only, the processing status changes to Prepared, and the system status changes to PREP \(Prepared\)\.

The approvers review the template to ensure that the data entered is accurate\. If any correction or additional information is required, it can be revoked and resubmitted after all the information has been documented correctly\.

 Note

Ensure that you have the appropriate authorization to perform these tasks\. For more information, see [Authorization Objects](09-authorization-objects-and-business-roles.md) [and Business Roles](09-authorization-objects-and-business-roles.md)\.

## <a id="_Toc229173529"></a>Issuing Approvals

The approvers review the template and approve if the information is accurate\. The Approve button is enabled for those approvals for which the approver has the authorization\. Mandatory approvals can be issued only in the sequence they are assigned in the Customizing settings\. This means that the second approval request will be enabled only after the first approval request has been approved\.

 Note

If two or more mandatory approval types are displayed in a sequence, only the first mandatory approval type is enabled at a time\. The subsequent mandatory approval type is enabled only after the previous one has been approved\. However, if a mandatory approval type is followed by an optional approval type \(or vice versa\), both the approval types are enabled at the same time\. This is applicable only if you have maintained a hierarchy sequence for the approval types\.

An approver can add remarks or comments while issuing the approval and the *Approval History *is updated with these comments\. Once the approval is issued, the Revoke button is enabled\. This function can be used by the approver to withdraw the previously granted permission\.

If an isolation certificate template has mandatory and optional approvals assigned, the processing status changes to Partially Approved on receiving all the mandatory approvals, and to Fully Approved on receiving all the mandatory and the optional approvals\.

## <a id="_Toc229173530"></a>Revoking Approval

An approver can withdraw the approval after it has been issued\. Choose the Revoke button and add the reason why the approval has been revoked\. The *Approval History *records the details\. The Revoke action can be performed in the reverse sequential order in which the approvals are issued\. The Approve button reappears once the approval has been revoked\.

## <a id="_Toc229173531"></a>No Approval Required

If no approval type has been assigned to your planning plant and the isolation certificate template type, the Approvals tab will be empty and, in that case, no approval is required for the template to proceed to the next phase\. When the template is submitted for approval, the processing status is changed to No Approval Required\.
