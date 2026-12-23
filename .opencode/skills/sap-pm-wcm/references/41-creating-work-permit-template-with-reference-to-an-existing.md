# Creating Work Permit Template with Reference to an Existing Template
Source: SAP S/4HANA 2025 FPS01 – PM-WCM

You can create a work permit template with reference to an existing work permit template\. The new template is created as a replica with most of the data copied directly from the reference record\.

To create the new record, select the *Planning Plant*, the *Work Permit Template Type*, and the *Reference Work Permit Template *in the New Work Permit Template popup screen\.

Ensure that the reference template meets the following requirements:

- The reference template has the processing status Partially Approved, Fully Approved, or No Approval Required\. A template with the processing status Cancelled / Rejected, Suspended, Marked for Deletion, or Closed cannot be used for creating a new work permit template\.
- The reference template and the new template belong to the same planning plant\.
- The reference template is valid when the new work permit template is created\.

On entering the details, the work permit template object page loads with the data filled for the fields on the General Information, Object List, Safety Requirements, Assigned Certificate Templates, Partners, and Attachments tabs from the reference template\. The *Reference Work Permit Template *field on the General Information tab shows description of the reference template\. The *Validity *in the *General Data *section and the approval types on the Approvals tab are inherited from the Customizing settings of the work permit template type\.

If the reference work permit template has any safety certificate templates or isolation certificate templates attached, the new work permit template is generated with those templates\. These assigned templates are shown on the Assigned Certificate Templates tab\.
