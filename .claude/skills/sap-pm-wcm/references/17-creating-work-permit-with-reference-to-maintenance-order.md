# Creating Work Permit with Reference to Maintenance Order
Source: SAP S/4HANA 2025 FPS01 – PM-WCM

## <a id="_Toc229173333"></a>Context

A maintenance order contains the data relevant to a maintenance activity\. When a work permit is created with reference to an order, the data associated with the maintenance activity is copied over and assigned directly to the work permit\.

 Note

You cannot use a closed maintenance order to create a work permit\.

## <a id="_Toc229173334"></a>Procedure

1. Open the Create Work Permit Request app using one of the following options:
	- Select the tile on the SAP Fiori launchpad\.
	- Open the Manage Work Permits app and choose the Create button\.
	- Open a maintenance order in the Change Maintenance Order or Display Maintenance Order app and select  Additional Functions  Manage Work Permits \. If the order is already assigned to a work permit, you need to choose the Create button in the Manage Work Permits app to start the work permit creation\. For details and prerequisites, refer to the information about work permits under [Maintenance Order](https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/e72f747389b340229f7fa343975bfa57/b1b69953d1ddb27ae10000000a423f68.html?locale=en-US&state=PRODUCTION&version=2025.001)\.
2. In the New Work Permit popup screen, select the *Planning Plant *and the *Work Permit Type*\. From the work permit types maintained for the specific planning plant, select the type which supports your work activity\.

 Note

The following image is available only in English\.

![diagram](images/17-creating-work-permit-with-reference-to-maintenance-order-img1.png)

 Note

If your work permit type only has an external number range defined in Customizing, a mandatory field called *Work Permit Number *appears in the New Work Permit popup screen\. You need to enter a number that lies within the external number range maintained in your configuration settings\. The work permit number you enter appears on the header of

the work permit as soon as the work permit object page has been loaded\. The work permit number field is optional if both external and internal number ranges have been maintained in Customizing\.

1. For the *Reference Maintenance Order *field, select the maintenance order that you want to associate with the work permit\.

 Note

If you start the work permit creation from within a maintenance order, the planning plant and the reference maintenance order are copied from that maintenance order\.

1. Choose Continue\.

The work permit object page loads with the data copied from the maintenance order\. The order gets linked to the work permit on the Assigned Orders tab and the quick link oﬀers a direct navigation to the order\.

Based on the data maintained for the order, the fields in the *General Data *\(*Description*, *Long Text*\), *Reference Object*, *Responsibility *\(*Main Work Center*, *Main Work Center Plant*, *Authorization Group*, *Planner Group*\), and *Location Data Reference Object *\(*Maintenance Plant*, *Location*, *Room*, *Plant Section*\) are copied over to the work permit\. The *Validity *details, items configured for the Nature of Work categories, and the approval types on the Approvals tab are filled based on how the values are maintained in the configuration of the work permit type\.

If any field is missing data from the reference record or if you want to modify any existing values, use the values help and select your entries\.To know what each field signifies and how to change the values, refer to the steps in the procedure [Creating Work Permit Independently](20-creating-work-permit-independently.md)\.

 Note

For creating a work permit, the *Main Work Center *is the only mandatory field\. You can include other key items even after the work permit has been created\.

1. Choose Create\.

The system automatically saves the record as a draft as soon as you enter the work permit object page\. After you have entered your data, you can either select Create to proceed with creating the work permit or Discard Draft to cancel your changes and delete the draft\.

## <a id="_Toc229173335"></a>Results

The work permit has been generated with a work permit number which can be the system\-generated ID \(internal number range\) or the number you have entered \(external number range\) based on the number range assigned to your work permit type\. The work permit has been created with the data copied from the reference maintenance order\.

The Association with Permit to Work field in the reference maintenance order is updated with the value Relevant for Work Permit\. If you open the order and select Additional Functions  Manage Work Permits , you can display a prefiltered list of the work permits that are associated with this order\.
