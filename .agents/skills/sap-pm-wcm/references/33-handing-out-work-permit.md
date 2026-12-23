# Handing out Work Permit
Source: SAP S/4HANA 2025 FPS01 – PM-WCM

## <a id="_Toc229173388"></a>Context

Once the work permit has been printed, it can be handed out to the technicians so that they are in possession of all the necessary information related to the required work\. The command Hand Out Work Permit appears only after the command Print Work Permit has been executed\.

Prerequisites

- Ensure that you have the appropriate authorization to perform this task\. For more information, see [Authorization Objects](09-authorization-objects-and-business-roles.md) [and Business Roles](09-authorization-objects-and-business-roles.md)\.
- The status of the approvals and the implementation of the safety precautions are checked in the work permit and the assigned safety certificates before the work permit is handed out\.
	- The system status of the work permit must be Work Permit Printed \(PWP\)\.
	- The mandatory safety precautions with the setting Blocks Work Permit Handout in the Customizing activity Assign Safety Precautions \(*Work Permit*\) must be implemented\. For more information, see [Validating Implementation of](30-validating-implementation-of-safety-precautions.md) [Safety Precautions](30-validating-implementation-of-safety-precautions.md)\.
	- All the Action Block entries in the Customizing activity Assign Approval Types \(*Safety Certificate*\) must be addressed\. The approval types with the setting *Work Permit Hand\-out *must be approved and *Work Permit Print *must not have changed from its *Approved *status\. For more information, see [Validating Approvals in Safety](31-validating-approvals-in-safety-certificates.md) [Certificates](31-validating-approvals-in-safety-certificates.md)\.
	- The mandatory safety precautions with the settings Blocks Work Permit Handout in the Customizing activity

Assign Safety Precautions \(*Safety Certificate*\) must be implemented\.

- 
	- All the Action Block entries in the Customizing activity Assign Approval Types \(*Isolation Certificate*\) must be addressed\. The approval types with the setting *Work Permit Hand\-out *must be approved and *Work Permit Print *must not have changed from its *Approved *status\. For more information, see [Approvals in Isolation Certificate](85-approvals-in-isolation-certificate.md)\.
- Ensure that you have selected the Maintain Issue History checkbox in the Customizing activity Maintain Permit to Work Profile for Planning Plant\.

## <a id="_Toc229173389"></a>Procedure

1. Choose Hand Out Work Permit from the Change Status dropdown list\.

A confirmation message appears asking you to confirm whether you want to hand out the work permit\. If you have selected the Maintain Issue History checkbox for your planning plant, the following screen appears:

 Note

The following image is available only in English\.

![diagram](images/33-handing-out-work-permit-img1.png)

1. To select the technician, go to the value help and select the business partner\.

 Note

To enable the handout to a technician, the Personnel Number \(HR\) and the Business Partner must be synchronized\.

1. Add comments if any, and choose Hand Out\.

 Note

Use *Comments *if the work permit is being handed out to someone who does not have a user in the system, for example, a contractor\.

## <a id="_Toc229173390"></a>Results

The work permit is handed out and the Issue History is updated with the relevant details, such as *Issued By*, *Issued To*, and *Issued At*\. *Issued To *is updated on the header of the work permit\. The processing status of the work permit is changed to Live / Handed out and the system status is changed to WPHO \(Work Permit Handed Out\)\.
