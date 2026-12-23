# Creating New Safety Certificate Template
Source: SAP S/4HANA 2025 FPS01 – PM-WCM

## <a id="_Toc229173445"></a>Context

The following procedure describes how to create a new safety certificate template\.

## <a id="_Toc229173446"></a>Procedure

1. Open the Manage Safety Certificate Templates app from the SAP Fiori launchpad\.

 Note

The following image is available only in English\.

![diagram](images/60-creating-new-safety-certificate-template-img1.png)

1. Select the *Planning Plant *and the *Safety Certificate Template Type*\. From the template types maintained for the specific planning plant, select the type which supports your work activity\.

 Note

If your safety certificate template type only has an external number range defined in the Customizing activity, a mandatory field called *Safety Certificate Template Number *appears in the New Safety Certificate Template popup screen\. You need to enter a number that lies within the external number range maintained in the Customizing settings\. The number you have entered appears in the header of the safety certificate template as soon as the template object page has been loaded\. The safety certificate template number is optional if both external and internal number ranges have been maintained in the Customizing\.

1. Choose Continue\.

The safety certificate template object page loads with the values defined for your template type in the Customizing settings\. *Validity Start *and *Validity End *on the General Information tab and the approval types on the Approvals tab are displayed based on how the values are maintained in the Customizing settings\. If no default values are maintained for the validity, system uses the current date and time as the default values\.

 Note

The start time of the validity period is stored in the system time zone in Customizing; however, it is converted into the user's time zone when it is displayed in the safety certificate template\.

1. On the General Information tab, enter the required details:
	1. In the *General Data *section, enter a *Description*\. If necessary, you can add further details in the *Long Text *field\.

 Note

The description you entered will be displayed as the template title\. You can add texts of up to 40 characters\.

- 
	1. In the *Reference Object *section, select the technical object to specify the functional location or equipment you want to link with the safety certificate template\. If your selected technical object has data maintained in the master record, the data for the fields in the *Responsibility *and the *Location Data *sections are inherited from the technical object\. If no data is maintained, you need to manually enter the data for *Main Work Center*, *Authorization Group*, and *Planner Group *using the value help\.

 Note

If data has already been entered in the *Main Work Center*, *Authorization Group*, and *Planner Group *before the technical object has been selected, your data will be retained\. The fields will inherit the data from the technical object only when they are empty\.

 Note

The *Main Work Center *is the only mandatory field for creating a safety certificate template\. You can include other key items even after the template has been created\.

- 
	1. In the *Administrative Information*, the name of the user who is creating the template and the creation date and time are displayed\.

1. On the Safety Precautions tab, add safety precautions\. Choose the Add button to view the safety precautions maintained for your template type in the Customizing activity Assign Safety Precautions\. Select the items to add them to the safety certificate template\.

 Note

If no safety precautions are assigned to the specific certificate type and planning plant combination, the Add button does not show any items\.

The safety precautions in the safety certificate template can control the processing of the work permit based on the settings in the Customizing activity Assign Safety Precautions \(*Safety Certificate*\)\. These settings are applied when the safety certificate template is employed to generate a safety certificate, and subsequently associated with a work permit\.

1. On the Object List tab, choose the Add button to assign additional technical objects\.

From the Add Technical Objects screen, select your entries and choose OK\.

1. On the Assigned Permit Templates tab, choose the Add button to assign work permit templates\. You can assign work permit templates only after the safety certificate template has been approved\. For more information, see [Assigning Work](64-assigning-work-permit-templates-to-safety-certificate-templa.md) [Permit Templates to Safety Certificate Template](64-assigning-work-permit-templates-to-safety-certificate-templa.md)\.
2. On the Partners tab, choose the Add button and select *Partner Function *from the Add Partner screen that appears\.
	1. Based on the partner determination procedure configured for the planning plant, the list of partner functions appears\. Select the partner and choose Add\.
	2. For each partner function, select the *Partner Number *to associate the required data, such as *Partner Name *and

*Address*, to the partner\.

1. On the Approvals tab, you can add authorized users who can approve the safety certificate template\. The template shows the list of approval types maintained for the template type for which the Copy Approval Automatically checkbox has been selected in the Customizing activity Assign Approval Types\. If you want to include additional approval types, choose the Add button and select the items from the list\. Approval types are marked as mandatory or optional based on the settings in the Customizing configuration\.

 Note

An approval type is displayed only if its usage is not blocked in the Customizing activity Define Approval Types\.

The approval types in the safety certificate template can control the processing of the work permit based on the settings in the Customizing activity Assign Approval Types \(*Safety Certificate*\)\. These settings are applied when the safety certificate template is employed to generate a safety certificate, and subsequently associated with a work permit\.

1. On the Attachments tab, select the *Document Type to Upload*, and choose:
	1. *Upload *to add a document from your local folder
	2. *Add a link *to include a URL
	3. *Assign Doc *to add documents from the Document Info Record
2. Choose Create\.

## <a id="_Toc229173447"></a>Results

The safety certificate template is created with the safety certificate template number\. The processing status is changed to

Planning and Preparation and the system status is changed to Created\.
