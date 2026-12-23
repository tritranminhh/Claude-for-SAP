# Assigning Safety Certificates to Work Permit
Source: SAP S/4HANA 2025 FPS01 – PM-WCM

A safety certificate can be integrated with a work permit when the maintenance job requires additional control measures\. The safety certificate becomes a requirement when an associated safety precaution needs a certificate to ensure the completion of its enclosed safety requirements\. When it is assigned to a work permit \(or vice versa\), it becomes mandatory that the safety requirements in the certificate are implemented before the work permit is printed/issued\.

## <a id="_Toc229173355"></a>Context

A safety certificate can be attached to a work permit manually or it can be generated from the reference objects\. You can assign safety certificates to a work permit in the following ways:

Manually:

- When a safety certificate is assigned to a work permit in the Manage Work Permits app
- When a work permit is assigned to a safety certificate in the Manage Safety Certificates app

From Reference Objects:

- When a work permit is created with reference to a work permit template that has safety certificate templates assigned
- When a work permit is created with reference to another work permit that has safety certificates assigned

The assignment is updated in the respective sections in the Manage Work Permits and the Manage Safety Certificates apps\. Safety certificates must meet the following conditions when they are assigned to a work permit:

- The work permit and the safety certificates must belong to the same planning plant\.
- The safety certificates must not be closed, canceled, or deleted\.
- The safety certificates must be valid at the time of assignment\.

The following procedure explains how to assign safety certificates manually in a work permit:

## <a id="_Toc229173356"></a>Procedure

1. On the Assigned Certificates tab, choose Add\.

The Safety Certificates screen appears with the available safety certificates\.

1. Select the required safety certificates and choose OK\.

You are only allowed to add safety certificates when the work permit is in a specific processing status\. This is determined by the option that has been selected for the field Work Permit Assignment Restriction in the Customizing activity Maintain Permit to Work Profile for Planning Plant\. The following options are available:

- 
	- *No Control*: Safety certificates can be assigned or unassigned irrespective of the work permit status\.
	- *Work Permit has been Prepared*: Restricts the assignment in the work permit processing status PREP and beyond\. You can assign or unassign safety certificates while the work permit is in planning and preparation status\. Once the

work permit has been submitted, you cannot assign any new certificates or remove assigned certificates\.

- 
	- *Final Work Permit has been Printed*: Restricts the assignment in the work permit processing status PWP and beyond\. You can assign or unassign safety certificates until the work permit has been printed\. Once the work permit has been printed, you cannot assign any new certificates or remove assigned certificates\.

1. Select the required safety certificates and choose OK\.
2. Choose Save to add the items to the work permit\.

## <a id="_Toc229173357"></a>Results

The selected safety certificates are assigned to the work permit\. The Approvals in Work Permit Process section displays the approval status of all the process\-relevant approval types that are part of the assigned safety certificates\.
