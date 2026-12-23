# Additional Applications
Source: SAP S/4HANA 2025 FPS01 – PM-WCM

## <a id="_Toc229173597"></a>Definition

[WCM object](111-wcm-object.md) in [work clearance management](104-classic-work-clearance-management.md)\. In addition to a work clearance application, which represents the safety certificate especially for the [lockout/tagout](122-lockouttagout.md), it may be necessary to consider additional safety measures, for example, for radiation protection, fire protection, or boiler inspections\.

## <a id="_Toc229173598"></a>Use

The additional applications can only be used in the [enhanced model](107-enhanced-model.md) of work clearance management\. They are combined with the [work clearance applications](114-work-clearance-application.md) under the [work approval](112-work-approval.md)\.

The additional applications are industry specific and necessary if other safety measures must be managed in the system as independent WCM objects\.

You have two options for creating additional applications:

- You can define them through Customizing settings\.
- You can use the ABAP Workbench to program them\. To facilitate programming and guarantee integration in the enhanced model, a general application is available that can be used as a copy template for programming\.

## <a id="_Toc229173599"></a>Structure

Additional applications are subordinate to the work approval\.

 Note

Note the following rules of assignment:

  An application can be assigned to several work approvals, and vice versa\. \(Assignment rule R4\)  An application can be assigned to several work approvals, and vice versa\. \(Assignment rule R4\)

 A work approval can be assigned to several applications of an application type\. For example, it is possible for several work clearance applications to be assigned to one work approval\. \(Assignment rule R5\) A work approval can be assigned to several applications of an application type\. For example, it is possible for several work clearance applications to be assigned to one work approval\. \(Assignment rule R5\)

If you work with [work permits](14-working-with-work-permits.md), the following additional restriction applies:

  An application can only be assigned to one work approval, and only if work permits are created for an operation\.  An application can only be assigned to one work approval, and only if work permits are created for an operation\.

![diagram](images/115-additional-applications-img1.png)One work approval can, however, be assigned to several applications\. \(Restriction for assignment rule R4\) The following graphic illustrates the possible links: One work approval can, however, be assigned to several applications\. \(Restriction for assignment rule R4\) The following graphic illustrates the possible links:

In addition to the system statuses that apply for all WCM objects, the following system status is also possible for the additional applications:

| ID | Name | Meaning |
|---|---|---|
| WPHO | Work permit handed out | The work permit is handed out\. The work permit is printed\. This status can be revoked\. |