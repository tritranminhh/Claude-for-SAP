# Creating New Isolation Certificate Template
Source: SAP S/4HANA 2025 FPS01 – PM-WCM

## <a id="_Toc229173524"></a>Context

The following procedure describes how to create a new isolation certificate template\.

## <a id="_Toc229173525"></a>Procedure

1. Open the Manage Isolation Certificate Templates app from the SAP Fiori launchpad\.
2. Choose Create\.

 Note

The following image is available only in English\.

![diagram](images/94-creating-new-isolation-certificate-template-img1.png)

1. Select the *Planning Plant *and the *Isolation Certificate Template Type*\. From the template types maintained for the specific planning plant, select the type which supports your work activity\.

 Note

If your isolation certificate template type only has an external number range defined in the Customizing activity, a mandatory field called *Isolation Certificate Template Number *appears in the New Isolation Certificate Template popup screen\. You need to enter a number that lies within the external number range maintained in the Customizing settings\. The number you have entered appears in the header of the isolation certificate template as soon as the template object page has been loaded\. The isolation certificate template number is optional if both external and internal number ranges have been maintained in the Customizing\.

1. Choose Continue\.

The isolation certificate template object page loads with the values defined for your template type in the Customizing settings\. *Validity Start *and *Validity End *on the General Information tab and the approval types on the Approvals tab are

displayed based on how the values are maintained in the Customizing settings\. If no default values are maintained for the validity, system uses the current date and time as the default values\.

 Note

The start time of the validity period is stored in the system time zone in Customizing; however, it is converted into the user's time zone when it is displayed in the isolation certificate template\.

1. On the General Information tab, enter the required details:
	1. In the *General Data *section, enter a *Description*\. If necessary, you can add further details in the *Long Text *field\.

 Note

The description you entered will be displayed as the template title\. You can add texts of up to 40 characters\.

- 
	1. In the *Reference Object *section, select the technical object to specify the functional location or equipment you want to link with the isolation certificate template\. If your selected technical object has data maintained in the master record, the data for the fields in the *Responsibility *and the *Location Data *sections are inherited from the technical object\. If no data is maintained, you need to manually enter the data for *Main Work Center*, *Authorization Group*, and *Planner Group *using the value help\.

 Note

If data has already been entered in the *Main Work Center*, *Authorization Group*, and *Planner Group *before the technical object has been selected, your data will be retained\. The fields will inherit the data from the technical object only when they are empty\.

 Note

The *Main Work Center *is the only mandatory field for creating an isolation certificate template\. You can include other key items even after the template has been created\.

- 
	1. In the *Administrative Information*, the name of the user who is creating the template and the creation date and time are displayed\.

1. On the Items tab, enter the required details:
	1. Select the appropriate options from the Technical Object Type drop\-down such as Equipment \(E\), Functional Location \(F\), or Technical object w/o master data \(N\) for items not linked to any technical object\.
	2. Enter the Technical Object using the value help\.
	3. Select the appropriate Operational Group from the drop\-down\. The drop\-down shows the option whichever you have configured in the Customizing\.
	4. Select the Tagging Condition and Tagging Type using the value help for an item; the corresponding Untagging Condition and Untagging Type will automatically be filled in, provided you have maintained these untagging settings for that tagging condition and tagging type in Customizing\.
2. On the Object List tab, choose the Add button to assign additional technical objects\.

From the Add Technical Objects screen, select your entries and choose OK\.

1. On the Assigned Permit Templates tab, choose the Add button to assign work permit templates\. You can assign work permit templates only after the isolation certificate template has been approved\. For more information, see [Assigning Work](98-assigning-work-permit-templates-to-isolation-certificate-tem.md) [Permit Templates to Isolation Certificate Template](98-assigning-work-permit-templates-to-isolation-certificate-tem.md)\.
2. On the Approvals tab, you can add authorized users who can approve the isolation certificate template\. The template shows the list of approval types maintained for the template type for which the Copy Approval Automatically checkbox has been selected in the Customizing activity Assign Approval Types\. If you want to include additional approval types, choose the Add button and select the items from the list\. Approval types are marked as mandatory or optional based on the settings in the Customizing configuration\.

 Note

An approval type is displayed only if its usage is not blocked in the Customizing activity Define Approval Types\.

The approval types in the isolation certificate template can control the processing of the work permit based on the settings in the Customizing activity Assign Approval Types \(*Isolation Certificate*\)\. These settings are applied when the isolation certificate template is employed to generate an isolation certificate, and subsequently associated with a work permit\.

1. On the Attachments tab, you can do the following:
	1. *Upload *to add a document from your local folder
	2. *Download *to download a document from the system
	3. *Delete *to delete a document from the system
	4. *Add URL *to include a URL to the system
	5. *Edit URL *to edit a URL in the system
	6. *Rename *to edit the name of the documents in the system
2. Choose Create\.

## <a id="_Toc229173526"></a>Results

The isolation certificate template is created with the isolation certificate template number\. The processing status is changed to

Planning and Preparation and the system status is changed to CRTE \(Created\)\.
