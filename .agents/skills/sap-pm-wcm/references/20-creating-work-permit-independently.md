# Creating Work Permit Independently
Source: SAP S/4HANA 2025 FPS01 – PM-WCM

## <a id="_Toc229173345"></a>Context

The following procedure explains how to create a work permit from scratch\. All the required data must be entered manually when a work permit is created independent of any reference records\.

## <a id="_Toc229173346"></a>Procedure

1. Open the Create Work Permit Request app from the SAP Fiori launchpad\.

Alternatively, you can use the Manage Work Permits app and choose the Create button\.

1. In the New Work Permit popup screen, select the *Planning Plant *and the *Work Permit Type*\. From the work permit types maintained for the specific planning plant, select the type which supports your work activity\.
2. Choose Continue\.

The work permit object page loads with the values defined for the work permit type in the Customizing settings\. *Validity Start*, *Validity End*, items configured for the *Nature of Work *categories on the General Information tab, and approval types on the Approvals tab are displayed based on how the values are maintained in the Customizing\. If no default values are maintained for the validity, the system uses the current date and time as the default values\.

 Note

The start time of the validity is stored in system time zone in Customizing; however, it is converted into the user's time zone when it is displayed in the work permit\.

You can increase the validity hours up to the maximum hours set for the Maximum Validity of Work Permit in the Customizing configuration Define Work Permit Types\. You can also extend the validity after the work permit has been created\. For more information, see [Extending Validity of Work Permit](27-extending-validity-of-work-permit.md)\.

1. On the General Information tab, enter the required details:
	1. In the *General Data *section, enter the *Description*\. If necessary, you can add further details in the *Long Text *field\.

 Note

The description you entered will be displayed as the work permit title\. You can use texts up to 40 characters long\.

- 
	1. In the *Reference Object *section, select the technical object to specify the functional location or the equipment you want to link with the work permit\. If your selected technical object has data maintained in the master record, the fields in the *Responsibility *and the *Location Data Reference Object *will inherit the data\. If no data is maintained, you can manually enter your data using the value helps\.

 Note

If the data has already been entered in the *Responsibility *section before the technical object is selected, your data will be retained\. The fields inherit the data from the technical object only when they are empty\.

 Note

For creating a work permit, the *Main Work Center *is the only mandatory field\. You can include other key items even after the work permit has been created\.

- 
	1. In the *Administrative Information *section, the name of the user who is creating the work permit and the date and time are displayed\.
	2. In the *Nature of Work *section, the list of nature of work groups and items assigned to your work permit type are displayed\. Select the items and choose the Add button to include them to your work permit\.

1. On the Object List tab, choose the Add button to assign additional technical objects\.

From the Add Technical Objects screen, select your entries and choose OK\.

1. On the Safety Requirements tab, add safety precautions and personal protective equipment\.
	1. In the *Safety Precautions *section, choose the Add button to view the safety precautions maintained for your work permit type in the Customizing configuration Assign Safety Precautions\. From the Add Safety Precautions screen, select the required items and choose OK\.

 Note

Based on the settings in the Customizing activity, your safety precautions may need safety certificates to be attached\. You need to assign the relevant safety certificates before the work permit is submitted for approval\. For more information, see [Assigning Safety Certificates to Work Permit](23-assigning-safety-certificates-to-work-permit.md)\.

- 
	1. Add personal protective equipment from the PPE item list\. Choose Add Personal Protective Equipment to view the items maintained for your work permit type in the Customizing configuration Assign Personal Protective Equipment\. From the Add Personal Protective Equipment screen, select the required items and choose OK\.

1. On the Assigned Certificates tab, select the safety certificates and the isolation certificates you need to assign to the work permit\. The Approvals in Work Permit Process section displays all the approvals that are pending from the associated certificates\.
2. On the Assigned Orders tab, choose the Add button to include additional orders\. For more information see [Preparing Work](29-preparing-work-permit-for-printing.md) [Permit for Printing](29-preparing-work-permit-for-printing.md)\.
3. On the Partners tab, choose the Add button and select *Partner Function *from the Add Partner screen that appears\.
	1. Based on the partner determination procedure configured for the planning plant, the list of partner functions appears\. Select the partner and choose Add\.
	2. For each partner function, select the *Partner Number *to associate the required data, such as, *Partner Name *and

*Address *to the partner\.

1. On the Approvals tab, you can add authorized users who can approve the work permit\. The work permit shows the list of approval types that have been maintained for the work permit type and marked as Copy Approval Automatically in the Customizing activity Assign Approval Types \. If you want to include additional approval types maintained in the configuration, choose the Add button and select the approval types from the list\. The approval types are displayed in sequential order if their hierarchy levels have been defined in the Customizing settings\. The approval types can be mandatory or optional based on their settings\.

 Note

An approval type is displayed only if its usage is not blocked in the Customizing activity Define Approval Types\.

1. On the Comments tab, the long text boxes can be utilized to provide more information about the task\.
2. On the Attachments tab, select Document type to Upload, and choose:
	1. *Upload *to add a document from your local folder
	2. *Add a link *to include a URL
	3. *Assign Doc *to add documents from the Document Info Record
3. Choose Create\.

## <a id="_Toc229173347"></a>Results

A new work permit is created with the work permit number\. The processing status is changed to Planning and Preparation and the system status is changed to Created\.
