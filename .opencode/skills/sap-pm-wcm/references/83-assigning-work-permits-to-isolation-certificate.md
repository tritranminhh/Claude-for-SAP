# Assigning Work Permits to Isolation Certificate
Source: SAP S/4HANA 2025 FPS01 – PM-WCM

A work permit can be linked to an isolation certificate when the maintenance job requires isolating equipment, systems, or hazardous energy sources \(e\.g\., electrical, mechanical, hydraulic, pneumatic\) before work begins\. When a work permit is associated with an isolation certificate \(or vice versa\), all isolation measures defined in the certificate must be implemented and verified before the work permit is printed/issued\.

## <a id="_Toc229173493"></a>Context

A work permit can be attached to an isolation certificate in the following ways:

- By creating the isolation certificate with reference to a work permit
- When the work permit is assigned to an isolation certificate in the Manage Isolation Certificates app
- When an isolation certificate is assigned to a work permit in the Manage Work Permits app

The assignment is reflected in the respective sections of both Manage Isolation Certificates and Manage Work Permits apps\.

You can associate a work permit with an isolation certificate, provided that the isolation certificate does not have the processing status Cancelled, Marked for Deletion, or Closed\. During the assignment, the system checks whether the assignment is allowed in

the current state of the work permit\. You can maintain the Customizing settings to control the work permit assignment within the isolation certificate\.

The following procedure explains how to manually assign work permits in an isolation certificate:

## <a id="_Toc229173494"></a>Procedure

1. On the Assigned Permits tab, choose Add\.

The Work Permits screen appears with the available work permits\.

1. Select the required work permits and choose OK\.

You are allowed to add work permits only if they are in Planning and Preparation status\.

Choosing a work permit beyond the Planning and Preparation status will prompt an error message\.

1. Choose Save to add the items to the isolation certificate\.

## <a id="_Toc229173495"></a>Results

The selected work permits are assigned to the isolation certificate\.
