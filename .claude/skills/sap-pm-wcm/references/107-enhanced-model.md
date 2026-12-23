# Enhanced Model
Source: SAP S/4HANA 2025 FPS01 – PM-WCM

## <a id="_Toc229173564"></a>Definition

A model structure that defines the relationships between the following [WCM objects](111-wcm-object.md) :

- [Work approval](112-work-approval.md)
- [Applications](122-lockouttagout.md)

 [Work clearance application](114-work-clearance-application.md)

 [Additional applications](115-additional-applications.md)

- [Operational WCD](118-operational-wcd.md)

## <a id="_Toc229173565"></a>Use

Use of the enhanced model is advisable if the system should be used to track other [safety measures](122-lockouttagout.md) , such as radiation protection, worker safety, and fire protection, in addition to [lockout/tagout](122-lockouttagout.md) \.

## <a id="_Toc229173566"></a>Structure

The [architecture](105-architecture.md) of the enhanced model is as follows:

![diagram](images/107-enhanced-model-img1.png)

 Note

Note the following assignment rules:

- 
	- A work approval can be assigned to several orders\. However, an [order](109-order.md) can only ever be assigned to one work approval\. \(Assignment rule R3\)
	- An application can be assigned to several work approvals, and vice versa\. \(Assignment rule R4\)
	- A work approval can be assigned to several applications of an application type\. For example, it is possible for several work clearance applications to be assigned to one work approval\. \(Assignment rule R5\)

If you work with [work permits](14-working-with-work-permits.md) , the following additional restrictions apply:

- 
	- A work approval can only be assigned to one order\. An order can only be assigned to one work approval\. \(Restriction for assignment rule R3\)
	- An application can only be assigned to one work approval, and only if work permits are created for an operation\.

![diagram](images/107-enhanced-model-img2.png)One work approval can, however, be assigned to several applications\. \(Restriction for assignment rule R4\) The following graphic illustrates the possible links:
