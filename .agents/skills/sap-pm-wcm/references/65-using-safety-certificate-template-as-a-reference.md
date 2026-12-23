# Using Safety Certificate Template as a Reference
Source: SAP S/4HANA 2025 FPS01 – PM-WCM

Safety certificate templates simplify the generation of safety certificates\. You can assign safety certificate templates to a work permit template and use it as a reference for generating work permits\. In that case, safety certificates are generated from the certificate templates after the creation of the work permit\.

The following conditions are verified while the safety certificate template is used for reference:

- The reference template must have the processing status Partially Approved, Fully Approved, or No Approval Required\.
- A template with the processing status Cancelled / Rejected, Suspended, Marked for Deletion, or Closed cannot be used as a reference\.
- The reference template must be valid when it is used for creating the safety certificate\.
- The Reference Safety Certificate Type maintained for the safety certificate template type and the safety certificate type you have currently chosen must be the same\.
- The safety certificate template assigned to the work permit template must meet the following requirements in order to generate the safety certificates:
	- In the definition of the relevant safety certificate template type in the Customizing activity Define Safety Certificate Template Types, you have maintained a value in the field Reference Safety Certificate Type\. If no value is maintained, no safety certificate will be generated from the safety certificate template\.
	- The default safety certificate type associated with the safety certificate template type must be configured with an internal number range\.

For more information about how a certificate template can be used for generating the safety certificates, see [Creating Safety](52-creating-safety-certificate-with-reference-objects.md) [Certificate with Reference Objects](52-creating-safety-certificate-with-reference-objects.md)\.
