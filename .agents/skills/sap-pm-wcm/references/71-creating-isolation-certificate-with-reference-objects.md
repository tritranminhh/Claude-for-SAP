# Creating Isolation Certificate with Reference Objects
Source: SAP S/4HANA 2025 FPS01 – PM-WCM

You can create an isolation certificate with reference to an isolation certificate template and/or an open work permit\. If a reference object is used when creating the isolation certificate, most of the data is directly copied from the corresponding object\.

Creating an Isolation Certificate with Reference to an Isolation Certificate or an Isolation Certificate Template

To create an isolation certificate with reference to a certificate or a certificate template, select the *Planning Plant*, the *Isolation Certificate Type*, and the *Reference Isolation Certificate / Template *in the New Isolation Certificate popup screen\.

Ensure that the isolation certificate or the isolation certificate template meets the following requirements:

- The reference isolation certificate or isolation certificate template type and the isolation certificate type belong to the same planning plant\.
- The Reference Certificate Type maintained for the reference template type in the Customizing activity Define Isolation Certificate Template Type and the isolation certificate type you have currently chosen are the same\.
- The reference template has the processing status Partially Approved, Fully Approved, or No Approval Required\. A template with the processing status Cancelled / Rejected, Suspended, Marked for Deletion, or Closed cannot be used for creating an isolation certificate\.

Similarly, if you are referencing the isolation certificate, the certificate must be in the processing status Fully Approved or No Approval Required\. A certificate with the processing status Cancelled, Suspended, Marked for Deletion, or Closed cannot be used for creating an isolation certificate\.

- The reference template is valid when it is used for the creation of an isolation certificate\.

On entering the details, the isolation certificate object page loads with the data filled for the fields on the General Information, Object List, Partners, and Attachments tabs from the reference template\. The *Reference Isolation Certificate Template *and the *Reference Isolation Certificate *field on the General Information tab shows the description of the reference template\. The *Validity *in the *General Data *section and the approval types on the Approvals tab are inherited from the Customizing settings of the isolation certificate type\.

Creating an Isolation Certificate with Reference to a Work Permit

To create an isolation certificate with reference to a work permit, select the *Planning Plant*, the *Isolation Certificate Type*, and the

*Reference Work Permit *in the New Isolation Certificate popup screen\. Ensure that the work permit meets the following requirements:

- Only open work permits are allowed for reference\.
- The status of the reference work permit must be in Planning and Preparation status\. For more information, see [Assigning](83-assigning-work-permits-to-isolation-certificate.md) [Work Permits to Isolation Certificate](83-assigning-work-permits-to-isolation-certificate.md)\.
- The work permit is valid when it is used for the creation of isolation certificate\.

On entering the details, the isolation certificate object page loads with the data filled for the fields on the General Information, Object List, Partners, and Attachments tabs from the reference work permit\. The *Reference Work Permit *field on the General Information tab shows the description of the reference work permit and the work permit is linked to the isolation certificate on the Assigned Permits tab\. The *Validity *in the *General Data *section and the approval types on the Approvals tab are inherited from the Customizing settings of the isolation certificate type\.

Creating with Reference to Isolation Certificate or Isolation Certificate Template and a Work Permit

To create an isolation certificate with reference to isolation certificate or isolation certificate template and a work permit, select the *Planning Plant*, the *Isolation Certificate Type*, the *Reference Isolation Certificate*, or the *Reference Isolation Certificate Template *, and the *Reference Work Permit *in the New Isolation Certificate popup screen\.

Based on the Customizing setting in the Maintain Permit to Work Profile for Planning Plant, the system copies the relevant data from the selected isolation certificate or template into the new certificate\. The copied information is stored in the General Information tab, and the system automatically establishes the link between the work permit and the isolation certificate, which is reflected on the Assigned Permits tab\.
