# Assigning Isolation Certificates Templates to Work Permit Template
Source: SAP S/4HANA 2025 FPS01 – PM-WCM

By assigning isolation certificate templates, you can incorporate additional control measures into the work permit template\. When this work permit template is used for creating a work permit, isolation certificates are generated from the attached certificate templates and assigned to the work permit after its creation\.

## <a id="_Toc229173416"></a>Context

The following procedure explains how to assign an isolation certificate template in a work permit template using the Manage Work Permit Templates app:

## <a id="_Toc229173417"></a>Procedure

1. On the Assigned Certificate Templates tab, choose Add\.

The Isolation Certificate Templates screen appears with the available certificate templates\.

1. Select the required isolation certificates and choose OK\.

You can assign multiple isolation certificate templates to a work permit template\. The assignment is allowed only if the following conditions are met:

- 
	- The isolation certificate template and the work permit template must belong to the same planning plant\.
	- The isolation certificate template must be approved \(processing status Partially Approved, Fully Approved, or No Approval Required\)\.
	- The isolation certificate template cannot have the processing status Closed, Cancelled, or Marked for Deletion\.

 Note

You can add or remove an assignment only when the work permit template has the status *CRTE \(Created\)*\. Once the work permit template has been submitted for approval, isolation certificate templates cannot be assigned or

unassigned anymore\.

1. Choose Save\.

## <a id="_Toc229173418"></a>Results

The isolation certificate templates have been assigned to the permit template and are displayed in the Assigned Certificate Templates tab\.

 Note

When an isolation certificate template is assigned to a work permit template \(or vice versa\), the assignment is updated in the respective sections in the Manage Work Permit Templates and the Manage Isolation Certificate Templates apps\.
