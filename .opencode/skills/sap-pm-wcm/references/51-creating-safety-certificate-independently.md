# Creating Safety Certificate Independently
Source: SAP S/4HANA 2025 FPS01 – PM-WCM

## <a id="_Toc229173427"></a>Context

The following procedure explains how to create a safety certificate from scratch\. All the required data must be entered manually when a safety certificate is created independent of any reference records\.

## <a id="_Toc229173428"></a>Procedure

1. Open the Manage Safety Certificates app from the SAP Fiori launchpad and choose Create\.
2. In the New Safety Certificate popup screen, select the *Planning Plant *and the *Safety Certificate Type*\. From the safety certificate types maintained for the specific planning plant, select the type which supports your work activity\.

 Note

The following image is available only in English\.

![diagram](images/51-creating-safety-certificate-independently-img1.png)

 Note

If your safety certificate type only has an external number range defined in the Customizing activity, a mandatory field called *Safety Certificate Number *appears in the New Safety Certificate popup screen\. You need to enter a number that lies within the external number range maintained in the configuration settings\. The safety certificate number you enter appears on the header of the safety certificate as soon as the safety certificate object page has been loaded\. The safety certificate number field is optional, if both external and internal number ranges are maintained in the Customizing configuration\.

1. Choose Continue\.

The safety certificate object page loads with the values defined for the safety certificate type in the Customizing settings\. *Validity Start *and *Validity End *on the General Information tab, as well as the approval types on the Approvals tab are displayed based on how the values are maintained in the Customizing settings\. If no default values are maintained for the validity, the system uses the current date and time as the default values\.

 Note

The start time of the validity period is stored in the system time zone in Customizing; however, it is converted into the user's time zone when it is displayed in the safety certificate\.

You can increase the validity hours up to the maximum hours set for the Maximum Validity of Safety Certificate in the Customizing activity Define Safety Certificate Types\.

1. On the General Information tab, enter the required details:
	1. In the *General Data *section, enter a *Description*\. If necessary, you can add further details in the *Long Text *field\.

 Note

The description you entered will be displayed as the safety certificate title\. You can add texts of up to 40 characters\.

- 
	1. In the *Reference Object *section, select the technical object to specify the functional location or the equipment you want to link with the safety certificate\. If your selected technical object has data maintained in the master record,

the fields in the *Responsibility *and the *Location Data *sections will inherit the data\. If no data is maintained, you can manually enter your data using the value help\.

 Note

If the data has already been entered in the *Responsibility *section before the technical object is selected, your data will be retained\. The fields inherit the data from the technical object only when they are empty\.

 Note

For creating a safety certificate, the *Main Work Center *is the only mandatory field\. You can include other key items even after the safety certificate has been created\.

- 
	1. In the *Administrative Information *section, the name of the user who is creating the safety certificate and the date and time are displayed\.

1. On the Safety Precautions tab, choose the Add button to view the safety precautions maintained for your safety certificate type in the Customizing activity Assign Safety Precautions \(*Safety Certificate*\)\. From the Add Safety Precautions screen, select the required items and choose OK\.

 Note

If no safety precautions are assigned to the specific certificate type and planning plant combination, the Add button does not show any items\.

The safety precautions in the safety certificate can control the processing of the work permit based on the settings in the Customizing activity Assign Safety Precautions \(*Safety Certificate*\)\. The settings are only applied when the safety certificate is assigned to a work permit\.

1. On the Object List tab, choose the Add button to assign additional technical objects\.

From the Add Technical Objects screen, select your entries and choose OK\.

1. On the Assigned Permits tab, choose the Add button to assign work permits\. For more information, see [Assigning Work](53-assigning-work-permits-to-safety-certificate.md) [Permits to Safety Certificate](53-assigning-work-permits-to-safety-certificate.md)\.
2. On the Partners tab, choose the Add button and select *Partner Function *from the Add Partner screen that appears\.
	1. Based on the partner determination procedure configured for the planning plant, the list of partner functions appears\. Select the partner and choose Add\.
	2. For each partner function, select the *Partner Number *to associate the required data, such as *Partner Name *and

*Address*, to the partner\.

1. On the Approvals tab, you can add authorized users who can approve your safety certificate\. The Approvals tab shows the list of approval types maintained for the safety certificate type for which the Copy Approval Automatically checkbox has been selected in the Customizing activity Assign Approval Types \(*Safety Certificate*\)\. If you want to include additional approval types maintained in the configuration, choose the Add button and select the approval types from the list\. The approval types are displayed in sequential order if their hierarchy levels have been defined in the Customizing settings\. The approval types can be mandatory or optional based on their settings\.

 Note

An approval type is displayed only if its usage is not blocked in the Customizing activity Define Approval Types\.

The approval types in the safety certificate can control the processing of the work permit based on the settings in the Customizing activity Assign Approval Types \(*Safety Certificate*\)\. The settings are applied only when the safety certificate is assigned to a work permit\.

1. On the Attachments tab, select the *Document type to Upload *and choose:
	1. *Upload *to add a document from your local folder
	2. *Add a link *to include a URL
	3. *Assign Doc *to add documents from the Document Info Record
2. Choose Create\.

## <a id="_Toc229173429"></a>Results

The safety certificate is generated with a safety certificate number that can be a system\-generated ID \(internal number range\) or the number you have entered \(external number range\) based on the number range assigned to your safety certificate type\.
