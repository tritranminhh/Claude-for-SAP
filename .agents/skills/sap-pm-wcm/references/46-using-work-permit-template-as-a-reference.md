# Using Work Permit Template as a Reference
Source: SAP S/4HANA 2025 FPS01 – PM-WCM

Work permit templates simplify the generation of work permits\. You can assign safety certificate templates and isolation certificate templates to the work permit template and use it as a reference for generating work permits\. In that case, safety certificates are generated from the safety certificate templates after the creation of the work permit\.

The following conditions are verified when the work permit template is used as a reference:

- The template must have the processing status Partially Approved, Fully Approved, or No Approval Required\.
- A template with the processing status Cancelled / Rejected, Suspended, Marked for Deletion, or Closed cannot be used as a reference\.
- The Reference Work Permit Type maintained for the work permit template type and the work permit type you have currently chosen must be the same\.

 Note

If you have not maintained the Reference Work Permit Type in the Customizing activity, you can use any work permit type with your reference template type\.

- The reference template must be valid when it is used for creating the work permit\.

The safety certificate template assigned to the work permit template must meet the following requirements in order to generate the safety certificates:

- In the definition of the relevant safety certificate template type in the Customizing activity Define Safety Certificate Template Types, you have maintained a value in the field Reference Safety Certificate Type\. If no value is maintained, no

safety certificate will be generated from the safety certificate template\.

- The default safety certificate type associated with the safety certificate template type must be configured with an internal number range\.

Similarly, the isolation certificate template assigned to the work permit template must meet the following requirements in order to generate the isolation certificates:

- In the definition of the relevant isolation certificate template type in the Customizing activity Define Isolation Certificate Template Types, you have maintained a value in the field Reference Isolation Certificate Type\. If no value is maintained, no isolation certificate will be generated from the isolation certificate template\.
- The default isolation certificate type associated with the isolation certificate template type must be configured with an internal number range\.

For more information about how a template can be used for generating the work permits, see [Creating Work Permit with Reference](18-creating-work-permit-with-reference-to-work-permit-template.md) [to Work Permit Template](18-creating-work-permit-with-reference-to-work-permit-template.md)\.
