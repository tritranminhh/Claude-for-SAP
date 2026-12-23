# Creating Work Permit Template Independently
Source: SAP S/4HANA 2025 FPS01 – PM-WCM

## <a id="_Toc229173407"></a>Context

The following procedure describes how to create a new work permit template without any reference records\.

## <a id="_Toc229173408"></a>Procedure

1. Open the Manage Work Permit Templates app from the SAP Fiori launchpad\.

The New Work Permit Template screen appears:

 Note

The following image is available only in English\.

![diagram](images/40-creating-work-permit-template-independently-img1.png)

1. Select the *Planning Plant *and the *Work Permit Template Type*\. From the template types maintained for the specific planning plant, select the type which supports your work activity\.

 Note

If your work permit template type only has an external number range defined in the Customizing activity, a mandatory field called *Work Permit Template Number *appears in the New Work Permit Template popup screen\. You need to enter a number that lies within the external number range maintained in the Customizing settings\. The number you have entered appears in the header of the work permit template as soon as the template object page has been loaded\. The work permit template number is optional if both external and internal number ranges have been maintained in the Customizing\.

1. Choose Continue\.

The work permit template object page loads with the values defined for your template type in the Customizing settings\. *Validity Start*, *Validity End*, and the *Nature of Work *items on the General Information tab as well as the approval types on the Approvals tab are displayed based on how the values are maintained in the Customizing settings\. If no default values are maintained for the validity, the system uses the current date and time as the default values\.

You can increase the validity hours up to the maximum hours set for Maximum Validity of Work Permit in the Customizing activity Define Work Permit Template Types\.

 Note

The start time of the validity period is stored in the system time zone in Customizing; however, it is converted into the user's time zone when it is displayed in the work permit template\.

1. On the General Information tab, enter the required details:
	1. In the *General Data *section, enter a *Description*\. If necessary, you can add further details in the *Long Text *field\.

 Note

The description will be displayed as the template title\. You can add texts of up to 40 characters\.

- 
	1. In the *Reference Object *section, select the technical object to specify the functional location or equipment you want to link with the work permit template\. If your selected technical object has data maintained in the master record, the data for the fields in the *Responsibility *and the *Location Data of Reference Object *are inherited from the technical object\. If no data is maintained, you need to manually enter the data for *Main Work Center*, *Authorization Group*, and *Planner Group *using the value help\.

 Note

If data has already been entered in the fields *Main Work Center*, *Authorization Group*, and *Planner Group *before the technical object has been selected, your data will be retained\. The fields will inherit the data from the technical object only when they are empty\.

 Note

The *Main Work Center *is the only mandatory field for creating a work permit template\. You can include other key items even after the template has been created\.

- 
	1. In the *Administrative Information *section, the name of the user who is creating the template and the creation date and time are displayed\.
	2. In the *Nature of Work *section, the list of nature of work groups and the items assigned to your template type are displayed\. Select the items and choose the Add button to add them to your template\.

1. On the Object List tab, Choose the Add button to assign additional technical objects\.
2. On the Safety Requirements tab, add safety precautions and personal protective equipment\.
	1. In the *Safety Precaution *section, Choose the Add button to view the safety precautions maintained for your template type in the Customizing activity Assign Safety Precautions\. Select the items to add them to the work permit template\.
	2. Similarly, add personal protective equipment from the PPE item list\. The list shows the items maintained for the template type in the Customizing activity Assign Personal Protective Equipment\. Select the items to add them to the work permit template\.
3. On the Assigned Certificate Templates tab, choose the Add button in the Safety Certificate Templates section to assign safety certificate templates, and in the Isolation Certificate Templates section to assign isolation certificate templates\. For more information, see [Assigning Safety Certificate Templates to Work Permit Template](42-assigning-safety-certificate-templates-to-work-permit-templa.md) and [Assigning Isolation Certificates](43-assigning-isolation-certificates-templates-to-work-permit-te.md) [Templates to Work Permit Template](43-assigning-isolation-certificates-templates-to-work-permit-te.md)\.
4. On the Partners tab, choose the Add button and select the *Partner Function*\.

Based on the partner determination procedure configured for the planning plant, the list of partner functions appears\. Select the partner and choose Add\.

1. On the Approvals tab, you can add authorized users who can approve the work permit template\. The template shows the list of approval types maintained for the template type for which the Copy Approval Automatically checkbox has been selected in the Customizing activity Assign Approval Types\. If you want to include additional approval types, choose the Add button and select the items from the list\. Approval types are marked as mandatory or optional based on the settings in Customizing\.

 Note

An approval type is displayed only if its usage is not blocked in the Customizing activity Define Approval Types\.

1. On the Attachments tab, select the *Document Type to Upload*, and choose:
	1. *Upload *to add a document from your local folder
	2. *Add a link *to include a URL
	3. *Assign Doc *to add documents from the Document Info Record
2. Choose Create\.

## <a id="_Toc229173409"></a>Results

The work permit template is created with the work permit template number\. The processing status is changed to Planning and Preparation and the system status is changed to Created\.
