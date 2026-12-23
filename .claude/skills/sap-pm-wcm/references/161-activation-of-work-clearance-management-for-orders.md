# Activation of Work Clearance Management for Orders
Source: SAP S/4HANA 2025 FPS01 – PM-WCM

## <a id="_Toc229173771"></a>Use

In order to ensure that safety measures are performed for tasks, you must activate work clearance management for maintenance orders\. These [orders](109-order.md) are marked as WCM\-relevant orders\.

## <a id="_Toc229173772"></a>Prerequisites

In Customizing for Work Clearance Management you have configured work clearance management for the planning plant of the order\.

## <a id="_Toc229173773"></a>Features

There are two ways to activate work clearance management:

- Through [approvals](144-approvals.md) that you assign to the order and have configured in Customizing such that work clearance management is activated
- Through operations in orders with the control key WCM

 Note

As approvals can also be automatically assigned to an order using technical objects, work clearance management can also be activated automatically:

You have assigned an approval to a technical object\. The approval is set up in Customizing such that it activates work clearance management\. In addition, you have defined that this approval in the technical object is copied to the order as default value\.

If you create an order for this technical object, the approval of the technical object is automatically copied as the default value, thereby automatically activating work clearance management in the order\.

  Caution

If you have activated [valuation](162-valuation.md) , it also holds that a partially performed valuation prohibits a cancellation of the activation\.

As soon as release for execution has been issued, you can no longer cancel the activation\.

If you have activated [work clearance management at operation level](165-order-processing-with-approval-groups.md) , it also holds that you can no longer cancel the activation under the following conditions:

- 
	- If an approval group is assigned to a WCM\-relevant operation
	- If a [work clearance document](116-work-clearance-document.md) or an [operational step](https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/e72f747389b340229f7fa343975bfa57/0382b6535fe6b74ce10000000a174cb4.html?locale=en-US&state=PRODUCTION&version=2025.001) is assigned to a WCM\-relevant operation

## <a id="_Toc229173774"></a>Activities

If you have activated work clearance management, the WC Application pushbutton appears in the application toolbar of the [standard model](106-standard-model.md) , and the Work Approval pushbutton appears in the [enhanced model](107-enhanced-model.md) \.

 Note

If you have also activated valuation, you must have performed the valuation before the pushbutton appears\.
