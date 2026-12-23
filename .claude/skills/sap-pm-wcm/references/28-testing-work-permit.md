# Testing Work Permit
Source: SAP S/4HANA 2025 FPS01 – PM-WCM

## <a id="_Toc229173369"></a>Prerequisites

- The work permit must be in Partially Approved, Fully approved, or Ready for Issue status before it can be moved to the testing phase\.
- At least one isolation certificate must be attached to the work permit to enable the Start Test Cycle option in work permit processing\.

## <a id="_Toc229173370"></a>Executing Test Cycle in Work Permit

When you move a work permit to the test phase, the system evaluates the status of all assigned isolation certificates and updates the work permit and the isolation certificates accordingly\.

If all assigned isolation certificates are fully tagged and have the processing status PREP \(Prepared\), the system updates the work permit to TENT \(Temporary entry\) status and moves the associated isolation certificates to UNT \(Untaggable\) and Test \(Test Cycle\) status\. You can review the status updates for the isolation certificates in the application log\.

If at least one of the assigned isolation certificate is not tagged, the system displays an error message\.

After the work permit is moved to the test phase, the system displays an indicator that shows whether the items in the isolation certificate can be untagged\. If an associated certificate has successfully transitioned to UNT \(Untaggable\) and Test \(Test Cycle\) status, the Can be Untagged indicator shows Yes\. If the certificate has not transitioned to these statuses, the indicator shows No, indicating that the items in the isolation certificate cannot be untagged\.

## <a id="_Toc229173371"></a>Revoking Test Cycle from Work Permit

When you revoke the test cycle from a work permit, the system checks whether any item within the associated isolation certificate is in BTUG \(Begin Test Untagging\), PTST \(Test Tag Printed\), or ETUG \(Temporarily Untagged\) status\.

If none of the items are in BTUG \(Begin Test Untagging\), PTST \(Test Tag Printed\), or ETUG \(Temporarily Untagged\) status, the system allows you to revoke the test cycle\. The work permit is restored to its previous valid status, such as Partially Approved, Fully Approved, or Ready for Issue\. The system then evaluates whether any associated isolation certificates are still needed for other work permits that remain in the test phase\. If so, the isolation certificates continue to remain in the test cycle and only the current work permit exits testing\. If no other related work permits are in the test phase, the system removes the test\-related statuses from the isolation certificates\.

If any item within an assigned isolation certificate is in BTUG \(Begin Test Untagging\), PTST \(Test Tag Printed\), or ETUG \(Temporarily Untagged\) status, the system blocks you to remove the work permit from the test phase\.
