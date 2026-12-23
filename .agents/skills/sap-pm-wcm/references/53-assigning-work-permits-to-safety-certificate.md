# Assigning Work Permits to Safety Certificate
Source: SAP S/4HANA 2025 FPS01 – PM-WCM

A work permit can be linked to a safety certificate when the maintenance job demands additional control measures around specific equipment and plants\. When a work permit is associated with a safety certificate \(or vice versa\), it becomes mandatory that the safety requirements in the certificate are implemented before the work permit is printed/issued\.

## <a id="_Toc229173432"></a>Context

A work permit can be attached to a safety certificate in the following ways:

- By creating the safety certificate with reference to a work permit
- When the work permit is assigned to a safety certificate in the Manage Safety Certificates app
- When the safety certificate is assigned to a work permit in the Manage Work Permits app

The assignment is updated in the respective sections in the Manage Safety Certificates and the Manage Work Permits apps\. You can associate a work permit with a safety certificate, provided that the safety certificate does not have the processing status

Cancelled / Rejected, Marked for Deletion, or Closed\. During the assignment, the system checks whether the assignment is allowed in the current state of the work permit\. You can maintain the Customizing settings to control the work permit assignment within the safety certificate\.

The following procedure explains how to manually assign work permits in a safety certificate:

## <a id="_Toc229173433"></a>Procedure

1. On the Assigned Permits tab, choose Add\.

The Work Permits screen appears with the available work permits\.

1. Select the required work permits and choose OK\.

You are allowed to add work permits with specific processing statuses as determined by the option selected for the field Work Permit Assignment Restriction in the Customizing activity Maintain Permit to Work Profile for Planning Plant\. The following options are available:

- 
	- *No Control*: Work permit can be assigned or unassigned irrespective of its status\.
	- *Work Permit has been Prepared*: Prevents the assignment of work permits with the processing status Prepared for Approval and beyond\. You can assign \(or unassign\) a work permit while it has the processing status Planning and Preparation\. You cannot assign a work permit if it has already been submitted for approval\.
	- *Final Work Permit has been Printed*: Prevents the assignment of work permits with the processing status Ready for Issue and beyond\. You can assign or unassign a work permit before it is printed\.

Choosing a work permit beyond the designated status will prompt an error message\.

1. Select the required work permits and choose OK\.
2. Choose Save to add the items to the safety certificate\.

## <a id="_Toc229173434"></a>Results

The selected work permits are assigned to the safety certificate\.
