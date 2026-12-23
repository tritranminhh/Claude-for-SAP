# Submitting Isolation Certificate for Processing
Source: SAP S/4HANA 2025 FPS01 – PM-WCM

Once you have entered all required information and validated the details, the isolation certificate must be submitted for approval by authorized personnel from the relevant departments\. When you change the status to Submit for Approval, the certificate is routed to the approvers configured on the Approvals tab\. After submission, the isolation certificate becomes read\-only, and both the processing status and system status change to Prepared\. The system status remains Prepared even after all approvals are received\.

 Note

You must assign at least one work permit to the isolation certificate before submitting it for approval\. Submission is blocked if no work permit is assigned\.

Depending on the settings in the Customizing activity Assign Approval Types \(*Isolation Certificate*\), the approval process in the isolation certificate becomes mandatory for the processing \(printing, handing out\) of the work permit and the processing \(tagging, untagging, or test cycle\) of an item of the isolation certificate\.

After submission, the certificate remains in the Prepared status and continues to display Prepared even after all approvals are granted\.

## <a id="_Toc229173497"></a>Issuing Approvals

Approvers review the isolation certificate and, if the information is accurate, use the Approve button to issue approvals\. The Approve button is enabled only for approvals where the approver has the necessary authorization\. Mandatory approvals must be completed in the sequence defined in Customizing\. Subsequent mandatory approvals are enabled only after the prior ones are approved\.

Approvers can add remarks or comments during approval, and the Approval History is updated accordingly\. After an approval is issued, the Revoke button is enabled for the approver to withdraw the approval if needed\.

Impact of Approval on Operations

Approval influences two key areas:

- Work Permit Handling: If approval is not granted, the associated work permit will face restrictions—either during printing or when handing out the permit\.
- Isolation Certificate Item Processing: Approval also governs the processing of actions such as tagging, untagging, and executing test cycles for items in the isolation certificate\. Without approval, these operations remain restricted\.

## <a id="_Toc229173498"></a>Revoking Approval

An approver can withdraw a previously granted approval by selecting Revoke and entering the reason\. The Approval History logs the details\. The Revoke action can be performed in the reverse sequential order in which the approvals have been issued\. The Approve button reappears once an approval is revoked\.

## <a id="_Toc229173499"></a>No Approval Required

If there is no approval type assigned for your planning plant and the isolation certificate type, the Approvals tab will be empty\. In that case, no approval is required for the isolation certificate to proceed to the next phase\. When the isolation certificate is submitted for approval, the processing status changes to No Approval Required\.
