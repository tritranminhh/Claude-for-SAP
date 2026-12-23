# Mass Generation of Permit to Work Objects
Source: SAP S/4HANA 2025 FPS01 – PM-WCM

## <a id="_Toc229173540"></a>Use

The program Mass Generation of Permit to Work Objects allows you to automatically generate work permits and any associated safety and isolation certificates for maintenance orders, in particular for those orders that are created during the scheduling of maintenance plans\.

The program generates work permits for the maintenance orders that match the specified selection criteria and fulfill the required prerequisites\. The work permits are generated with reference to a work permit template and assigned to the respective maintenance orders\. If a valid safety and isolation certificate template is assigned to a work permit template, the system also generates a safety certificate and an isolation certificate and assigns it to the corresponding work permit\.

 Note

The system copies all relevant information from the work permit template to the work permit\. However, the system cannot copy partner details to a work permit\. If a work permit template contains any partner details, the system creates the corresponding work permits without these details\. The aﬀected work permits are listed in the message log so that you can maintain these details manually\.

## <a id="_Toc229173541"></a>Prerequisites

- Internal number assignment is defined in Customizing for work permits, safety certificates, and isolation certificates\. For more information, see [Customizing Settings](12-customizing-settings.md)\.
- The work permit templates and any assigned safety certificate templates and isolation certificate templates must meet the following requirements:
	- You have defined a reference work permit type for the specified work permit templates and a reference safety and isolation certificate type for the relevant safety and isolation certificate templates in the corresponding Customizing settings\.
	- The templates must be valid and have the processing status *Partially Approved*, *Fully Approved*, or *No Approval Required*\.
- If you want to enable the system to select the appropriate work permit templates for each maintenance order automatically, you need to perform the following steps:

1. Define a template determination logic by implementing the Business Add\-In BADI\_PTW\_DTMN\_TEMPLATES \(BAdI: Template Determination for Generation of Work Permits\)\.
2. Maintain the desired template assignments in the mapping table in transaction PTWDTMNTMPL\. For more information, see [Automatic Template Determination](102-automatic-template-determination.md)\.

- The orders have the system status *Created *\(CRTD\) or *Released *\(REL\)\.
- The orders are not locked by any user\.

## <a id="_Toc229173542"></a>Features

The Generate Permit to Work Objects app \(F9005\) and the Manage Determination of Permit Template application \(SAP GUI transaction PTWDTMNTMPL\) can be accessed both through their existing SAP GUI transactions and through corresponding Fiori tiles, providing flexible access based on user preference\.

To generate permit to work objects automatically, execute the program Mass Generation of Permit to Work Objects using transaction PTWMASSGEN\. You have the following options:

- Enter specific orders or select orders based on certain selection criteria, such as the order type, the main work center, or the basic start date\.
- Specify a single work permit template or determine that the system should select the appropriate template for each order automatically based on the determination logic you have implemented and the template assignments you have maintained for matching combinations of order type, planning plant, technical object and task list\. Note that the system only considers technical objects in the order header for the template determination\.
- Include orders with assigned work permits in the selection to generate additional work permits for these orders\. If you select this option, the system checks the reference templates of the existing work permits\. If none of them matches the work permit template used by this program, a new work permit is generated and assigned to the corresponding maintenance order\.
- Execute the program in test mode to perform the relevant validations without creating any work permits\.
- Access a detailed message log for the last program run via the application logs pushbutton in the program\. To access the message logs for previous program runs, use transaction SLG1 with object LOG\_WCM\_ML\. Assignments of work permits to maintenance orders are also logged under object EAM\.

For detailed information about the individual options, please refer to the program documentation in the system\.
