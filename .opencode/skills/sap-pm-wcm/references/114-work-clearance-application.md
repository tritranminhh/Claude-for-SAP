# Work Clearance Application
Source: SAP S/4HANA 2025 FPS01 – PM-WCM

## <a id="_Toc229173593"></a>Definition

[WCM object](111-wcm-object.md) in [work clearance management](104-classic-work-clearance-management.md)\. The work clearance application is the safety certificate specifically for

lockout/tagout\.

## <a id="_Toc229173594"></a>Use

It is used to control order processing with lockout/tagout and groups together [Operational WCDs](118-operational-wcd.md)\. These are controlled and monitored by the work clearance application\.

In the work clearance application, you can define which Operational WCDs are to be [created automatically](166-automatic-generation-of-wcm-objects.md)\.

## <a id="_Toc229173595"></a>Structure

Standard Model

In the [standard model](106-standard-model.md), a work clearance application is used to control communication between [WCM\-relevant orders](109-order.md) and Operational WCDs\. Through its direct assignment to the orders, the work clearance application uses the approval status to control the status "[Released for execution](109-order.md)" in the WCM\-relevant order\.

 Note

Note the following assignment rules:

- A work clearance application can be assigned to several orders\. However, an order can only be assigned to one work clearance application\. \(Assignment rule R1\)
- A work clearance application can be assigned to several Operational WCDs, and vice versa\. \(Assignment rule R2\)

Enhanced Model

In the [enhanced model](107-enhanced-model.md), a work clearance application is used to control communication between [work approvals](112-work-approval.md) and Operational WCDs\. It is subordinate to the work approval\.

 Note

Note the following assignment rules:

- An application can be assigned to several work approvals, and vice versa\. \(Assignment rule R4\)
- A work approval can be assigned to several applications of an application type\. For example, it is possible for several work clearance applications to be assigned to one work approval\. \(Assignment rule R5\)
- A work clearance application can be assigned to several Operational WCDs, and vice versa\. \(Assignment rule R2\) If you work with [work permits](14-working-with-work-permits.md), the following additional restriction applies:
- An application can only be assigned to one work approval, and only if work permits are created for an operation\.

One work approval can, however, be assigned to several applications\. \(Restriction for assignment rule R4\) The following graphic illustrates the possible links:

![diagram](images/114-work-clearance-application-img1.png)

In addition to the system statuses that apply for all WCM objects, the following system statuses are also possible for the work clearance application:

| ID | Name | Meaning |
|---|---|---|
| WPHO | Work permit handed out | The work permit is handed out\. The work permit is printed\. This status can be revoked\. |
| TEST | Test cycle | A switch to the test cycle is allowed for assigned Operational WCDs\. \(For more information about test cycles, see [Operational Cycle](123-operational-cycle.md)\.\) This status can be revoked\. |