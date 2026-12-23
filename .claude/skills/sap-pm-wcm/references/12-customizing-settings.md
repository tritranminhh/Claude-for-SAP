# Customizing Settings
Source: SAP S/4HANA 2025 FPS01 – PM-WCM

This topic contains the Customizing settings required to set up the correct functioning of the Permit to Work solution\. Based on the values defined in the Customizing settings, the Permit to Work can be tailored to suit your specific business needs\.

For the Customizing entries required for the Permit to Work scenarios, go to SAP Customizing Implementation Guide  Plant Maintenance and Customer Service  Work Clearance Management  Permit to Work \. The activities in this chapter are only applicable for the Permit to Work Fiori applications\.

 Note

This information is intended to help administrators or key users to set up the system\. For the proper functioning of the Permit to Work solution, ensure that the Customizing settings are accurately maintained\. Contact your administrator if you are missing any configuration settings\.

Maintain Permit to Work Profile for Planning Plant

In this Customizing activity, you define the application profile for a planning plant\. The settings activate the usage of the specific planning plant in a Permit to Work scenario\. You can define the relationships and settings for the planning plant required for the work permit, the safety certificate, and the isolation certificate assignments\. The settings also specify the restriction for the work permit assignment in the safety certificate and the isolation certificate\.

 Note

If you do not maintain these settings for a planning plant, you will not be able to use that plant in the Permit to Work solution\.

## <a id="_Toc229173322"></a>General Data

In this section, you define the data that can be used for both the work permit and the safety certificate\.

Define Authorization Groups

In this Customizing activity, you define authorization groups\. You can maintain the values required for performing the authorization checks\.

Define Nature of Work

In this Customizing activity, you define the groups that represent the nature of work such as Electric Work, Combustion, and Work at Height and create the relevant items to characterize the types of work involved in each work group \(Breaking Confinement, Chemical Handling\)\.

Define Personal Protective Equipment

In this Customizing activity, you define the groups that represent the personal protective equipment required for your area of work, such as Eye and Face Protection, Respiratory Protection, and Fire Protection\. You can also create items to represent the types of personal protective equipment required for each category, such as Fire Watch and Fire Extinguisher for Fire Protection\.

Define Safety Precautions

In this Customizing activity, you define the safety precaution groups to facilitate safe working environments in your area of work, such as Environment Conditions and Temperature\. You can also create items to represent the types of precautionary measures required for each category, such as Gloves, Eye protection/Face protection, Hearing protection, and Coats/Aprons\.

Define Approval Categories

In this Customizing activity, you define the approval categories which you can use to group the approval types together\.

Define Approval Types

In this Customizing activity, you to define the approval types you need for Permit to Work\. If the Usage block checkbox is set, the approval type cannot be used\.

## <a id="_Toc229173323"></a>Customizing Activities for Work Permits

Define Work Permit Types

In this Customizing activity, you define the work permit types and their settings for a planning plant\. Specify the number ranges for the work permit number and the default values for the validity settings\. If the validity settings are not maintained, the system will set the current date and time as the validity start and validity end date and time\.

 Note

Work permit types and work permit template types are mutually exclusive and cannot exist together with the same name\. For example, the system will not allow you to create both work permit type and work permit template type as HWP \(HWP \- Hot Work Permit Type, HWP \- Hot Work Permit Template Type\)\.

Define Work Permit Template Types

In this Customizing activity, you define the work permit template types and their relevant settings for your planning plant\.

Maintain Number Ranges

In this Customizing activity, you define the number ranges for the records\. The number can be allocated by the system \(internal number range\) or you can allocate the number yourself, which must lie within the external number range\.

Assign Nature of Work

In this Customizing activity, you assign the nature of work groups and items defined in the activity Define Nature of Work to a work permit type or a work permit template type\. When you map multiple work items with the same work group, the items are grouped together under the same work group when a work permit is created using the specific planning plant and work permit type \(or template type\) combination\.

Assign Personal Protective Equipment

In this Customizing activity, you assign the personal protective equipment groups \(PPE Groups\) and items \(PPE Items\) defined in the Define Personal Protective Equipment to a work permit type or a work permit template type\. When a work permit is created for the specific planning plant and the work permit type \(or template type\) combination, the Personal Protective Equipment section on the Safety Requirements tab displays the list of assigned personal protective equipment items within their respective categories\.

Assign Safety Precautions

In this Customizing activity, you assign the safety precaution \(SPR\) groups and items defined in the activity Define Safety Precautions to a work permit type or a work permit template type\. For a work permit, you can also configure the following restrictions:

- Any safety certificate type is required for the processing of the work permit
- Whether the safety precaution implementation controls any of the processes

 Note

Work permit templates cannot be controlled by these restrictions\.

When a work permit is created for the specific planning plant and the work permit type \(or template type\) combination, the Safety Precautions section on the Safety Requirements tab displays the list of assigned safety precautions items within their respective categories\. The configured safety certificate type needs to be attached to the work permit before it has been submitted for approval\.

Assign Approval Types

In this Customizing activity, you assign the approval types defined in the Define Approval Types to a work permit type or a work permit template type\. When you a create a work permit using the specific planning plant and the work permit type \(or template type\) combination, the Approvals tab displays all the approval types that are marked for Copy Approval Automatically in the ascending order of their hierarchy level\. Additional approval types which have not been marked for Copy Approval Automatically can be added manually using the Add button\. This prompts the approval types to rearrange in the increasing order of the hierarchy levels\. The hierarchy levels define the approval process and approvals can be issued only in the sequential order in which they are defined\. If hierarchy levels are not maintained, all the approval types are enabled together and issuing of approvals doesn't need to follow any order\.

 Note

If you maintain hierarchy levels for the approval types, ensure that you define numerical levels for all the approval types assigned in your work permit type/work permit template type\.

Approval types are marked mandatory or optional based on the settings in the configuration\.

Maintain Print Settings

In this Customizing activity, you maintain the print settings for the work permits and the work permit templates\. You can print a draft permit once the work permit has been created and a final permit after the required safety precautions have been implemented and all the mandatory approvals have been issued\.

## <a id="_Toc229173324"></a>Customizing Activities for Safety Certificates

Define Safety Certificate Types

In this Customizing activity, you define the safety certificate types and their settings for the planning plant\. Specify the number ranges for the safety certificate number and the default values for the validity settings\. If the validity settings are not maintained, the system will set the current date and time as the validity start and validity end date and time\.

Define Safety Certificate Template Types

In this Customizing activity, you define the safety certificate template types and their relevant settings for your planning plant\.

Maintain Number Ranges

In this Customizing activity, you define the number ranges for the records\. The number can be allocated by the system \(internal number range\) or you can allocate the number yourself, which must lie within the external number range\.

Assign Safety Precautions

In this Customizing activity, you assign the safety precaution \(SPR\) groups and items defined in the Define Safety Precautions to a safety certificate type or a safety certificate template type\. It can specify whether the safety precaution needs to be implemented and whether it blocks any actions in the permit to work process\. When a safety certificate is created for the specific

planning plant and the safety certificate type \(or template type\) combination, the Safety Precautions tab displays the list of assigned safety precautions items within their respective categories\. You can add the required safety precautions from the list\.

Assign Approval Types

In this Customizing activity, you assign the approval types defined in the Define Approval Types to a safety certificate type or a safety certificate template type\. When you a create a safety certificate using the specific planning plant and the safety certificate type \(or template type\) combination, the Approvals tab displays all the approval types that are marked for Copy Approval Automatically in the ascending order of their hierarchy level\. Additional approval types which have not been marked for Copy Approval Automatically flag disabled can be added manually using the Add button\. This prompts the approval types to rearrange in the increasing order of the hierarchy levels\. The hierarchy levels define the approval process and approvals can be issued only in the sequential order in which they are defined\. If hierarchy levels are not maintained, all the approval types are enabled together and issuing of approvals is not required to follow any order\. Approval types are marked mandatory or optional based on the settings in the configuration\.

 Note

If you maintain hierarchy levels for the approval types, ensure that you define numerical levels for all the approval types assigned in your safety certificate type/safety certificate template type\.

If you select the checkbox Process Relevancy Indicator for an approval type, an Action Block can be assigned during the printing or the handout of the work permit\. The block becomes active when the specific approval type has not been approved in the assigned safety certificate\.

Maintain Print Settings

In this Customizing activity, you maintain the print settings for the safety certificates and the safety certificate templates\. You can print a draft safety certificate once the certificate has been created and a final certificate after the required safety precautions have been implemented and all the mandatory approvals have been issued\.

## <a id="_Toc229173325"></a>Customizing Activities for Isolation Certificates

Maintain Number Ranges

In this Customizing activity, you define the number ranges for the records\. The number can be allocated by the system \(internal number range\) or you can allocate the number yourself, which must lie within the external number range\.

Maintain Number Ranges for Operational Tags

In this Customizing activity, you define the number ranges for tags\. The number can be allocated by the system \(internal number range\)\. External number assignment is not possible, so you cannot manually allocate numbers within an external range\.

Define Isolation Certificate Types

In this Customizing activity, you define the isolation certificate types and their settings for the planning plant\. Specify the number ranges for the isolation certificate number and the default values for the validity settings\. If the validity settings are not maintained, the system will set the current date and time as the validity start and validity end date and time\. You can specify the operation cycle to automate for the selected isolation certificate type in the Automate Operation Cycle section\. The operation cycle represents the sequence of activities in isolation management and consists of three phases: Tagging, Testing, and Untagging\.

Define Isolation Certificate Template Types

In this Customizing activity, you define the isolation certificate template types and their relevant settings for your planning plant\.

Assign Approval Types

In this Customizing activity, you assign the approval types defined in the Define Approval Types to an isolation certificate type or an isolation certificate template type\. When you a create an isolation certificate using the specific planning plant and the isolation certificate type \(or template type\) combination, the Approvals tab displays all the approval types that are marked for Copy Approval in the ascending order of their hierarchy level\. Additional approval types which have not been marked for Copy Approval flag disabled can be added manually using the Add button\. This prompts the approval types to rearrange in the increasing order of the hierarchy levels\. The hierarchy levels define the approval process and approvals can be issued only in the sequential order in which they are defined\. If hierarchy levels are not maintained, all the approval types are enabled together and issuing of approvals is not required to follow any order\. Approval types are marked mandatory or optional based on the settings in the configuration\.

 Note

If you maintain hierarchy levels for the approval types, ensure that you define numerical levels for all the approval types assigned in your isolation certificate type/isolation certificate template type\.

If you select the checkbox Process Relevancy Indicator for an approval type, an Action Block can be assigned during the printing or the handout of the work permit\. The block becomes active when the specific approval type has not been approved in the assigned isolation certificate\.

If you select an option from the Restriction for Item Processing drop\-down, the processing status of items is blocked until approvals are received\. The available options are Tagging, Untagging, and Test Cycle\.

In addition to the above settings, there are some settings to be defined for the operational cycle of an isolation certificate as shown below:

Maintain Operational Groups

In this Customizing activity, you define operational groups for your company\. Operational groups serve to categorize operational conditions that apply to technical objects during lockout/tagout procedures\.

Maintain Operational Conditions

In this Customizing activity, you define all operational conditions, which are specific states that items in an Operational Work Clearance Document \(WCD\) or Isolation Certificate must have to ensure safe lockout/tagout procedures\.

Maintain Operational Types

In this Customizing activity, you define the operational type\. Operational types enable greater diﬀerentiation between operational conditions for tagging and untagging\.

Maintain Operational Data

In this Customizing activity, you maintain the valid conditions for the combination of tagging and untagging\.

Check Consistency of Operational Data

In this Customizing activity, you can check whether the data settings for the switch are correct\.

Define Physical Blocking Types

In this Customizing activity, you define which physical blocking types are there\.

Maintain Conflict Rules

In this Customizing activity, you define user\-specific conflict rules that govern relationships between operational conditions or types within an operational group\.
