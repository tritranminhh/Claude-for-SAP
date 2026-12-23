# Creating Safety Certificate Template with Reference to an Existing Template
Source: SAP S/4HANA 2025 FPS01 – PM-WCM

You can create a safety certificate template with reference to an existing safety certificate template\. The new template is created as a replica with most of the data copied directly from the reference record\.

To create a safety certificate template with reference to another template, select the *Planning Plant*, the *Safety Certificate Template Type*, and the *Reference Safety Certificate Template *in the New Safety Certificate Template popup screen\.

Ensure that the reference template meets the following requirements:

- The reference template has the processing status Partially Approved, Fully Approved, or No Approval Required\. A template with the processing status Cancelled / Rejected, Suspended, Marked for Deletion, or Closed cannot be used for creating a new safety certificate template\.
- The reference template and the new template belong to the same planning plant\.
- The reference template is valid when it is used for creating the new safety certificate template\.

On entering the details, the safety certificate template object page loads with the data filled for the fields on the General Information, Object List, Safety Requirements, Partners, and Attachments tabs from the reference template\. The *Reference Safety Certificate Template *field on the General Information tab shows the description of the reference template\. The *Validity *in the *General Data *section and the approval types on the Approvals tab are inherited from the Customizing settings of the safety certificate template type\.

 Note

If work permit templates are part of the reference safety certificate template, they are not copied into the new record\. You can assign permit templates manually once the new certificate template has been approved\.
