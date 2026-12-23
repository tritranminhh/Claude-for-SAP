# Creating Safety Certificate with Reference Objects
Source: SAP S/4HANA 2025 FPS01 – PM-WCM

You can create a safety certificate with reference to a safety certificate template and/or an open work permit\. If a reference object is used when creating the safety certificate, most of the data is directly copied from the corresponding object\.

Creating a Safety Certificate with Reference to a Safety Certificate Template

To create a safety certificate with reference to a certificate template, select the *Planning Plant*, the *Safety Certificate Type*, and the

*Reference Safety Certificate Template *in the New Safety Certificate popup screen\. Ensure that the certificate template meets the following requirements:

- The reference certificate template type and the certificate type belong to the same planning plant\.
- The Reference Safety Certificate Type maintained for the reference template type in the Customizing activity Define Safety Certificate Template Types and the safety certificate type you have currently chosen are the same\.
- The reference template has the processing status Partially Approved, Fully Approved, or No Approval Required\. A template with the processing status Cancelled / Rejected, Suspended, Marked for Deletion, or Closed cannot be used for creating a safety certificate\.
- The reference template is valid when it is used for the creation of a safety certificate\.

On entering the details, the safety certificate object page loads with the data filled for the fields on the General Information, Safety Precautions, Object List, Partners, and Attachments tabs from the reference template\. The *Reference Safety Certificate Template *field on the General Information tab shows the description of the reference template\. The *Validity *in the *General Data *section and the approval types on the Approvals tab are inherited from the Customizing settings of the safety certificate type\.

Creating a Safety Certificate with Reference to a Work Permit

To create a safety certificate with reference to a work permit, select the *Planning Plant*, the *Safety Certificate Type*, and the

*Reference Work Permit *in the New Safety Certificate popup screen\. Ensure that the work permit meets the following requirements:

- Only open work permits are allowed for reference\.
- The status of the reference work permit meets the Work Permit Assignment Restriction set for your planning plant\. For more information, see [Assigning Work Permits to Safety Certificate](53-assigning-work-permits-to-safety-certificate.md)\.
- The work permit is valid when it is used for the creation of safety certificate\.

On entering the details, the safety certificate object page loads with the data filled for the fields on the General Information, Safety Precautions, Object List, Partners, and Attachments tabs from the reference work permit\. The *Reference Work Permit *field on the General Information tab shows the description of the reference work permit and the work permit is linked to the safety certificate on the Assigned Permits tab\. The *Validity *in the *General Data *section and the approval types on the Approvals tab are inherited from the Customizing settings of the safety certificate type\.

Creating with Reference to a Safety Certificate Template and a Work Permit

To create a safety certificate with reference to a safety certificate template and a work permit, select the *Planning Plant*, the *Safety Certificate Type*, the *Reference Safety Certificate Template*, and the *Reference Work Permit *in the New Safety Certificate popup screen\.

Upon entering the details, the data maintained in the certificate template is copied to the new certificate and a connection is established between the work permit and the safety certificate on the Assigned Permits tab\.
