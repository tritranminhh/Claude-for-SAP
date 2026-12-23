# Architecture
Source: SAP S/4HANA 2025 FPS01 – PM-WCM

## <a id="_Toc229173557"></a>Definition

A model structure that defines the relationships between individual [WCM objects](111-wcm-object.md) \.

## <a id="_Toc229173558"></a>Use

When representing the architecture of your work clearance management, you can choose between the [standard model](106-standard-model.md) and [enhanced model](107-enhanced-model.md) \.

The standard model comprises the following WCM objects:

- [Work clearance application](114-work-clearance-application.md)
- [Operational WCD](118-operational-wcd.md)
- [Work approval](112-work-approval.md)
- [Additional applications](115-additional-applications.md)

![diagram](images/105-architecture-img1.png)

You can decide on one model for each planning plant\. We recommend that you use:

- The standard model , if you only require [lockout/tagout](122-lockouttagout.md)
- The enhanced model , if you require other applications in addition to lockout/tagout, for example, fire or radiation protection, or if you work with [work permits](14-working-with-work-permits.md)

For both models certain assignment rules are determined for the relationships between the WCM objects\. You can restrict these relationships further in a company\-specific way\. For example, you can define that only one Operational WCD should be assigned to a work clearance application\.

 Note

Your choice of model determines which WCM objects you can use and which relationships these have to each other\. You are not required to use all WCM objects\.
