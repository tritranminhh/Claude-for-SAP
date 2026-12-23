# Extending Validity of Work Permit
Source: SAP S/4HANA 2025 FPS01 – PM-WCM

## <a id="_Toc229173365"></a>Context

You can extend the validity of a work permit if the work activity requires more time than originally assessed or if there is an unforeseen delay in the process\.

Before the work permit is created, you can change the validity by changing the *Validity End *date and time on the General Information tab\. For extending the validity of a work permit which has already been created, use the Extend Validity button in the header of the work permit\.

Prerequisites

- Ensure that you have the appropriate authorization to perform this task\. For more information, see [Authorization Objects](09-authorization-objects-and-business-roles.md) [and Business Roles](09-authorization-objects-and-business-roles.md)\.
- Ensure that the work permit is in *PREP *status or beyond\. You cannot extend the validity when the work permit is in cancelled, closed, or deleted status\.

## <a id="_Toc229173366"></a>Procedure

1. Choose Extend Work Permit in the work permit header\.
2. In the Extend Work Permit screen, select the date and time in the *Validity End *field\.

 Note

Ensure that the validity does not exceed the maximum validity hours set for the field Maximum Validity of Work Permit

in the Customizing activity Define Work Permit Types\.

1. Choose Save\.

## <a id="_Toc229173367"></a>Results

The *Validity End *field on the General Information tab is updated with the new date and time\.
