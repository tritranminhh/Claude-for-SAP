# Approvals in Isolation Certificate
Source: SAP S/4HANA 2025 FPS01 – PM-WCM

The approvals in the isolation certificate play a crucial role in controlling hazardous energy and supporting the safe execution of work\. The approvals can be set up in such a way that either the final printing or the handout of the work permit is blocked if the approvals have not been issued\. In addition, these approvals can also be configured to block item processing actions such as tagging, testing, and untagging until the required approvals have been issued\.

## <a id="_Toc229173501"></a>Prerequisites

Ensure that you have the appropriate authorization to perform this task\. For more information, see [Authorization Objects and](09-authorization-objects-and-business-roles.md) [Business Roles](09-authorization-objects-and-business-roles.md)\.

## <a id="_Toc229173502"></a>Context

The settings in the Customizing activity Assign Approval Types \(*Isolation Certificate*\) decides when the approvals in the isolation certificate become relevant\. If the Process Relevancy Indicator is set and the Action Block \(*Work Permit Print*, *Work Permit Hand\-out*\) and the Restriction for Item Processing \(*Tagging*, *Untagging*, *Test Cycle*\) is maintained for an approval type in the isolation certificate, the issue of approval is mandatory for the work permit to move to the next phase and for item processing to occur\.

 Note

The Approvals in Work Permit Process section displays the approval status of all the process\-relevant approval types that are part of the assigned isolation certificates\.

The following procedure explains how to process certificate approvals that blocks actions such as *printing *and *handout*\) a work permit, as well as actions like *Tagging*, *Untagging*, and *Test Cycle*\) for item processing:

## <a id="_Toc229173503"></a>Procedure

1. Go to the relevant isolation certificate and select Submit for Approval\.
2. Ensure that the relevant approvals have been issued by the required authorities\. For more information about isolation certificate approval process, see [Submitting Isolation Certificate for Processing](84-submitting-isolation-certificate-for-processing.md)\.

## <a id="_Toc229173504"></a>Results

Once all the required approval types are issued in the respective isolation certificates:

- 
	- The final printing or handout of the work permit will be unblocked\.
	- Item processing actions such as tagging, testing, and untagging will also be unblocked\.
	- The Approvals in Work Permit Process section will be updated with the latest approval status\.
