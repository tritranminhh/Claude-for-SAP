# Printing Safety Certificate
Source: SAP S/4HANA 2025 FPS01 – PM-WCM

## <a id="_Toc229173438"></a>Context

Once the safety certificate has been fully approved, it can be printed into an output form\. The following two print modes are available:

Print Draft Safety Certificate: Shows you what the printed safety certificate looks like before printing the final copy\. The draft print does not necessarily have all the required information and can be printed any time during the development of a certificate\.

Print Safety Certificate: Shows the completed safety certificate that contains the necessary information required for the execution of work\. The following mandatory activities need to be completed before a final print can be generated:

- All the mandatory approvals have been issued\.
- The mandatory safety precautions with the settings Blocks Printing of Final WP and Final SC in the Customizing activity

Assign Safety Precautions \(*Safety Certificate*\) have been implemented\.

Apart from the above conditions, the following prerequisites must be met for printing the draft and final work permits:

Prerequisites

- Ensure that you have the appropriate authorization to perform this task\. For more information, see [Authorization Objects](09-authorization-objects-and-business-roles.md) [and Business Roles](09-authorization-objects-and-business-roles.md)\.
- Ensure that you have configured the print settings in the Customizing activity Maintain Print Settings\. For more information, see [Customizing Settings](12-customizing-settings.md)\.

## <a id="_Toc229173439"></a>Procedure

1. To print a draft, select Print Draft Safety Certificate from the Print dropdown list\.

The draft safety certificate is generated\.

1. To print a final safety certificate, select Print Safety Certificate from the Print dropdown list\.

If all the prerequisites are met, the system generates the printed format of the approved safety certificate\.

 Note

The system triggers the SAPscript\-based form to generate the sample layout\. If you have maintained your output medium in the Customizing settings, the print command triggers the new form and prints the information in the associated layout\.

## <a id="_Toc229173440"></a>Results

Once the safety certificate has been printed, the processing status is changed to Certificate is Printed and the system status is changed to Work Permit Printed \(PWP\)\. The optional approvals can no longer be edited or issued after this point\.
