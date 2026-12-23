# Order
Source: SAP S/4HANA 2025 FPS01 – PM-WCM

## <a id="_Toc229173573"></a>Definition

An order is used for planning work as well as for planning and tracking the ensuing costs\.

In order to ensure that [safety measures](122-lockouttagout.md) are performed for work, you must activate [Work Clearance Management](104-classic-work-clearance-management.md) for maintenance orders\. These orders are referred to as WCM\-relevant orders\.

## <a id="_Toc229173574"></a>Use

The linking of orders to Work Clearance Management takes place at the header level of the order\.

You cannot perform the work for WCM\-relevant orders until you have issued the "release for execution" for these orders\. The following points are prerequisites for issuing the "release for execution" of a WCM\-relevant order:

- The architecture

 You have assigned a work approval or work clearance application\. This WCM object has been prepared\.

  The [approval status](144-approvals.md) of the assigned WCM object must have the status that is defined in Customizing\.

- The [valuation](162-valuation.md)

 All applications are valuated, that is, it is explicitly specified whether each application is mandatory\.

  The valuation is the basis of the "release for execution", that is, the applications valuated with "Yes" are mandatory\.

- The [WCM\-relevant operations](110-operations.md) if using approval groups

 An approval group is assigned to all WCM\-relevant operations\.

  All assigned approval groups are valuated, that is, it is explicitly specified whether each approval is mandatory\.

  Caution

The [release of the order](https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/e72f747389b340229f7fa343975bfa57/04c9b65334e6b54ce10000000a174cb4.html?locale=en-US&state=PRODUCTION&version=2025.001) \(status REL\) does not influence the " Release for execution " \(Status EXEC \) in work clearance management\. You can use this to set the order release considerably earlier than setting the "release for execution"\.

In Customizing you can define that the release for execution for the WCM\-relevant order is issued automatically if the corresponding prerequisites for the issue have been met\.

The following point is the prerequisite for confirmation that work is completed for a WCM\-relevant order:

- The completion of work has been confirmed for all WCM\-relevant operations\.

 Note

You can define in Customizing that a WCM object is created, assigned, and prepared automatically when you save a WCM\-relevant order\.

You can use the order data as a basis for [automatically generating WCM objects \.](https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/e72f747389b340229f7fa343975bfa57/ab82b6535fe6b74ce10000000a174cb4.html?locale=en-US&state=PRODUCTION&version=2025.001)

## <a id="_Toc229173575"></a>Structure

Standard Model

In the [standard model](106-standard-model.md) the WCM\-relevant order is assigned to the [work clearance application](114-work-clearance-application.md) \. The "release for execution" in the WCM\-relevant order is controlled by the approval status of the work clearance application\.

 Note

Note the following assignment rule:

- 
	- An order can only be assigned to one work clearance application\. A work clearance application can, however, be assigned to several orders\. \(Assignment rule R1\)

Enhanced Model

In the [enhanced model](107-enhanced-model.md) the WCM\-relevant order is assigned to the [work approval](112-work-approval.md) \. The "release for execution" in the WCM\-relevant order is controlled by the approval status of the work approval\.

 Note

Note the following assignment rule:

- 
	- An order can only be assigned to one work approval\. One work approval can, however, be assigned to several orders\. \(Assignment rule R3\)

If you work with [work permits](14-working-with-work-permits.md) , the following additional restriction applies:

- 
	- An order can only be assigned to one work approval\. A work approval can only be assigned to one order\. \(Restriction for assignment rule R3\)

The following figure illustrates the possible links:

![diagram](images/109-order-img1.png)

As well as the system statusesthat apply to all orders, the following system statuses can occur through the work clearance management for the order:

| ID | Name | Description |
|---|---|---|
| WCM | Work clearance management | [Work clearance management is activated](161-activation-of-work-clearance-management-for-orders.md) [for the order](161-activation-of-work-clearance-management-for-orders.md), that is, the order is WCM\-relevant\. The system automatically sets the status BLTC\. |
| VAL | Valuated | All [applications](122-lockouttagout.md) are [valuated](162-valuation.md)\. This status cannot be revoked manually\. |
| EXEC | Released for execution | You have issued the "release for execution" for the WCM\-relevant order, that is, the work can start\. This status cannot be revoked manually\. |
| WOCO | Work completed | The work for the WCM\-relevant order is completed\. This status cannot be revoked\. The system automatically revokes the statuses EXEC and BLTC\. |
| BLTC | Block technical completion | The technical completion of the WCM\-relevant order is not possible\. |
The following graphic shows the [order processing with valuation](164-order-processing-with-valuation.md) :

![diagram](images/109-order-img2.png)
