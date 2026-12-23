# Validating Approvals in Safety Certificates
Source: SAP S/4HANA 2025 FPS01 – PM-WCM

The approvals in the safety certificate play a crucial role in the work permit management process\. The approvals can be set up in such a way that either the final printing or the handout of the work permit is blocked if the approvals have not been issued\.

## <a id="_Toc229173379"></a>Prerequisites

Ensure that you have the appropriate authorization to perform this task\. For more information, see [Authorization Objects and](09-authorization-objects-and-business-roles.md) [Business Roles](09-authorization-objects-and-business-roles.md)\.

## <a id="_Toc229173380"></a>Context

The settings in the Customizing activity Assign Approval Types \(*Safety Certificate*\) decides when the approvals in the safety certificate become relevant\. If the Process Relevancy Indicator is set and the Action Block \(*Work Permit Print*, *Work Permit Hand\-out*\) is maintained for an approval type in the safety certificate, the issue of approval is mandatory for the work permit to move the next phase\.

 Note

The Approvals in Work Permit Process section displays the approval status of all the process\-relevant approval types that are part of the assigned safety certificates\.

The following procedure explains how to process the certificate approvals that blocks actions \(*printing*, *handout*\) in a work permit:

## <a id="_Toc229173381"></a>Procedure

1. Go to the relevant safety certificate and select Submit for Approval\.
2. Ensure that the relevant approvals have been issued by the required authorities\. For more information about safety certificate approval process, see [Submitting Safety Certificate for Approval](54-submitting-safety-certificate-for-approval.md)\.

## <a id="_Toc229173382"></a>Results

Once all the required approval types are issued in the respective safety certificates, you can move the work permit to the next phase\. The Approvals in Work Permit Process section will be updated with the latest approval status\.
