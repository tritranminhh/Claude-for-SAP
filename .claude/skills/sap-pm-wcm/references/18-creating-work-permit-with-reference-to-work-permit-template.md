# Creating Work Permit with Reference to Work Permit Template
Source: SAP S/4HANA 2025 FPS01 – PM-WCM

## <a id="_Toc229173337"></a>Context

When a work permit template is used for reference, most of the required data is filled directly from the referenced template\. To be able to use a work permit template as a reference object, the template should meet the prerequisites outlined in [Using Work](46-using-work-permit-template-as-a-reference.md) [Permit Template as a Reference](46-using-work-permit-template-as-a-reference.md)\.

To enable the creation of a work permit with reference to a template, Customizing settings need to be maintained consistently for the objects defined in the work permit type and the reference template type\.

You can create a work permit with reference to both a work permit template and a maintenance order\. In that case, the reference order will be directly assigned to the work permit in addition to the data copied from the reference template and displayed on the Assigned Orders tab\.

The following procedure describes how to create a work permit with reference to a work permit template\.

## <a id="_Toc229173338"></a>Procedure

1. Open the Create Work Permit Request app from the SAP Fiori launchpad\.

Alternatively, you can use the Manage Work Permits app and choose the Create button\.

1. In the New Work Permit popup screen, select the *Planning Plant *and the *Work Permit Type*\.
2. For the *Create with Reference to *field, select Template\.
3. For the *Reference Work Permit Template *field, select the work permit template that you want to use as the reference\. The list shows template types that are partially approved, fully approved, or for which no approval is required\. Select the record that corresponds to your requirement\.

 Note

If the Reference Work Permit Type configured for your reference template type in the Customizing activity Define Work Permit Template Types diﬀers from the *Work Permit Type *you have currently selected, you will receive an error message and be prevented from proceeding further\.

1. Choose Continue\.

The work permit object page loads with data filled for the fields on the General Information, Object List, Safety Requirements, Partners, and Attachments tabs from the reference template\. The *Reference Work Permit Template *field on the General Information tab shows the description of the reference template\. The validity information under *General Data *and the approval types on the Approvals tab are inherited from the Customizing settings of the work permit type\.

If any field is missing data from the reference record or if you want to modify any existing values, use the value help and select your entries\.To know what each field signifies and how to change the values, refer to the steps in the procedure [Creating Work Permit Independently](20-creating-work-permit-independently.md)\.

 Note

Ensure that data has been entered for the *Main Work Center*\.

1. Choose Create\.

## <a id="_Toc229173339"></a>Results

A new work permit has been created with the information copied from the reference work permit template\. If any safety certificate templates or isolation certificate templates are assigned in the work permit template, safety certificates and isolation certificates are generated through a background job during the permit creation process\. Based on the status of the job, the Assigned Certificates tab will display the generated safety certificates and isolation certificates after the work permit has been created\. You can check the Application Logs to view if any errors occurred during the certificate generation\.

The generation of safety certificates depends on the Reference Safety Certificate Type specified for each safety certificate template\. If no value has been maintained for the Reference Safety Certificate Type, the corresponding certificate will not be created from the certificate template\.

Similarly, the generation of isolation certificates depends on the Reference Isolation Certificate Type specified for each isolation certificate template\. If no value has been maintained for the Reference Isolation Certificate Type, the corresponding certificate will not be created from the certificate template\.

While creating the work permit, if you manually assign a certificate type identical to any of the default certificate types in the work permit template, the system will prioritize the manual assignment and ignore the default certificate generation for the specific template type\. The certificate will only be created based on the certificate type you’ve manually assigned\.
