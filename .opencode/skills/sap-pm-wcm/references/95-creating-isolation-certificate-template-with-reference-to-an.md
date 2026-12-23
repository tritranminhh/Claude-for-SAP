# Creating Isolation Certificate Template with Reference to an Existing Certificate and Template
Source: SAP S/4HANA 2025 FPS01 – PM-WCM

You can create an isolation certificate template with reference to an existing isolation certificate or an existing certificate template\. The new template is created as a replica with most of the data copied directly from the reference record\.

To create an isolation certificate template with reference to another template, select the *Planning Plant*, the *Isolation Certificate Template Type*, and the *Reference Isolation Certificate / Template *in the New Isolation Certificate Template popup screen\.

Ensure that the reference certificate or the template meets the following requirements:

- If you reference the certificate, it must have the processing status Fully Approved or No Approval Required or if you reference the certificate template,it must have the processing status Partially Approved, Fully Approved, or No Approval Required\. A Certificate or the template with the processing status Cancelled, Suspended, Marked for Deletion, or Closed cannot be used for creating a new isolation certificate template\.
- The reference certificate or the template and the new template belong to the same planning plant\.
- The reference certificate or the template is valid when it is used for creating the new isolation certificate template\.

On entering the details, the isolation certificate template object page loads with the data filled for the fields on the General Information, Items, Object List, Approvals, Partners, and Attachments tabs from the reference certificate or the template\. The *Reference Isolation Certificate Template *field or the *Reference Isolation Certificate *on the General Information tab shows the description of the reference template or the reference isolation certificate\. The *Validity *in the *General Data *section and the approval types on the Approvals tab are inherited from the Customizing settings of the isolation certificate template type\.

 Note

If work permit templates are part of the reference isolation certificate template, they are not copied into the new record\. You can assign permit templates manually once the new certificate template has been approved\.
