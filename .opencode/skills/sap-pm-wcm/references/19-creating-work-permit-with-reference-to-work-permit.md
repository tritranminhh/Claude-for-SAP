# Creating Work Permit with Reference to Work Permit
Source: SAP S/4HANA 2025 FPS01 – PM-WCM

## <a id="_Toc229173341"></a>Context

The following procedure describes how to create a work permit with reference to another work permit\. This is beneficial when a follow\-on work permit is required to continue with an existing task\.

To be used as a reference object, the work permit needs to meet the following requirements:

- The reference work permit is fully or partially approved, or does not require approval\.
- Both work permits belong to the same planning plant\.

 Note

You can create a work permit with reference to both an existing work permit and a maintenance order\. In that case, the reference order will be directly assigned to the work permit in addition to the data copied from the reference permit and displayed on the Assigned Orders tab\.

## <a id="_Toc229173342"></a>Procedure

1. Open the Create Work Permit Request app from the SAP Fiori launchpad\.

Alternatively, you can use the Manage Work Permits app and choose the Create button\.

1. In the New Work Permit popup screen, select the *Planning Plant *and the *Work Permit Type*\.
2. For the *Create with Reference to *field, select Permit\.
3. For the *Reference Work Permit *field, select the work permit for which the follow\-on permit needs to be created\.
4. Choose Continue\.

The work permit object page loads with data filled for the fields on the General Information tab \(*Description *and *Work Permit Long Text *in *General Data*, *Reference Object*, *Responsibility*, *Location Data Reference Object*, *Nature of Work*\), Object List tab, Safety Requirements tab, Assigned Certificates tab, Partners tab, and Attachments tab from the reference work permit\. The *Reference Work Permit *on the General Information tab shows description of the reference permit\. The validity information under *General Data *and the approval types on the Approvals tab are inherited from the Customizing settings of the work permit type\.

If any field is missing data from the reference record or if you want to modify any existing values, use the value help and select your entries\.To know what each field signifies and how to change the values, refer to the steps in the procedure [Creating Work Permit Independently](20-creating-work-permit-independently.md)\.

 Note

Ensure that data has been entered for the *Main Work Center*\.

1. Choose Create\.

## <a id="_Toc229173343"></a>Results

A new work permit has been created with the data copied from the reference work permit\. The Assigned Certificates tab shows the safety certificates and the isolation certificates generated from the reference work permit\.
