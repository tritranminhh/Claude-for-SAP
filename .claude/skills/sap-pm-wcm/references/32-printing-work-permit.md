# Printing Work Permit
Source: SAP S/4HANA 2025 FPS01 – PM-WCM

## <a id="_Toc229173384"></a>Context

To ensure that the work is performed in accordance with the pre\-approved safety procedures, the work permit needs to be formally issued as a physical document and handed out to the technicians\.

The following two print modes are available:

Print Draft Work Permit: Shows you what the printed work permit looks like before printing the final copy\. The draft print does not necessarily have all the required information and can be printed any time during the development of a work permit\.

Print Work Permit: Shows the completed work permit that contains the necessary information required for the execution of work\. The following mandatory activities need to be completed before a final print can be generated:

- All the mandatory approvals have been issued in the work permit and the assigned safety certificates and isolation certificates\.
- The mandatory safety precautions with the settings Blocks Printing of Final WP and Final SC in the Customizing activity

Assign Safety Precautions \(*Work Permit*, *Safety Certificate*\) have been implemented\.

Apart from the above conditions, the following prerequisites must be met for printing the draft and the final work permits:

Prerequisites

- Ensure that you have the appropriate authorization to perform this task\. For more information, see [Authorization Objects](09-authorization-objects-and-business-roles.md) [and Business Roles](09-authorization-objects-and-business-roles.md)\.
- Ensure that you have configured the print settings in the Customizing activity Maintain Print Settings\. For more information, see [Customizing Settings](12-customizing-settings.md)\.

## <a id="_Toc229173385"></a>Procedure

1. To print a draft, select Print Draft Work Permit from the Print dropdown list\.

The draft work permit is generated\.

1. To print a final work permit, select Print Work Permit from the Print dropdown list\.

If all the prerequisites are met, the system generates the printed format of the approved work permit\.

 Note

The system triggers the SAPscript\-based form to generate the sample layout\. If you have maintained your output medium in the Customizing settings, the print command triggers the new form and prints the information in the associated layout\.

## <a id="_Toc229173386"></a>Results

Once the work permit has been printed, the processing status is changed to Ready for Issue and the system status is changed to

Work Permit Printed \(PWP\)\. The optional approvals can no longer be edited or issued after this point\.
