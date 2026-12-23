# Using Isolation Certificate Template as a Reference
Source: SAP S/4HANA 2025 FPS01 – PM-WCM

Isolation certificate templates simplify the generation of isolation certificates\. You can assign isolation certificate templates to a work permit template and use it as a reference for generating work permits\. In that case, isolation certificates are generated from the certificate templates after the creation of the work permit\.

The following conditions are verified while the isolation certificate template is used for reference:

- The reference template must have the processing status Partially Approved, Fully Approved, or No Approval Required\.
- A template with the processing status Cancelled / Rejected, Suspended, Marked for Deletion, or Closed cannot be used as a reference\.
- The reference template must be valid when it is used for creating the isolation certificate\.
- The Reference Isolation Certificate Type maintained for the isolation certificate template type and the isolation certificate type you have currently chosen must be the same\.
- The isolation certificate template assigned to the work permit template must meet the following requirements in order to generate the isolation certificates:
	- In the definition of the relevant isolation certificate template type in the Customizing activity Define Isolation Certificate Template Types, you have maintained a value in the field Reference Isolation Certificate Type\. If no value is maintained, no isolation certificate will be generated from the isolation certificate template\.
	- The default isolation certificate type associated with the isolation certificate template type must be configured with an internal number range\.

For more information about how a certificate template can be used for generating the isolation certificates, see [Creating Isolation](71-creating-isolation-certificate-with-reference-objects.md) [Certificate with Reference Objects](71-creating-isolation-certificate-with-reference-objects.md)\.
