# Assigning Work Permit Templates to Isolation Certificate Template
Source: SAP S/4HANA 2025 FPS01 – PM-WCM

A work permit template can be integrated with an isolation certificate template and associate the work activity with additional control measures\. When a work permit template is assigned to an isolation certificate template \(or vice versa\), the assignment is updated in the respective sections in the Manage Isolation Certificate Templates and the Manage Work Permit Templates apps\.

## <a id="_Toc229173534"></a>Context

The following procedure explains how to assign a work permit template to an isolation certificate template using the Manage Isolation Certificate Templates app:

 Note

You can assign a work permit template only after the isolation certificate template has been approved \(processing status

Partially Approved, Fully Approved, or No Approval Required\)\.

## <a id="_Toc229173535"></a>Procedure

1. On the Assigned Permit Templates tab, choose Add\.

The Work Permit Templates screen appears with the available work permit templates\.

 Note

The Add button is not available before the isolation certificate template has been approved\.

1. Select the required work permit templates and choose OK\.

You can assign multiple work permit templates to an isolation certificate template\. The assignment is only allowed if the following conditions are met:

- 
	- The work permit template and the isolation certificate template belong to the same planning plant\.
	- The work permit template has the status *CRTE \(Created\)*\.

 Note

When removing an assigned work permit template, the system checks if the template has the status *CRTE \(Created\)*\. If the status has been changed, removing the assignment is not allowed\.

1. Choose Save to add the items to the isolation certificate template\.

## <a id="_Toc229173536"></a>Results

The work permit templates have been assigned to the isolation certificate template and are displayed in the Assigned Permit Templates tab\.
