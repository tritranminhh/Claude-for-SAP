# Stepwise Tagging
Source: SAP S/4HANA 2025 FPS01 – PM-WCM

## <a id="_Toc229173699"></a>Use

Instead of creating several [work clearance documents](116-work-clearance-document.md) , you can also group items in a work clearance document for switching\. This grouping is called an operational step\. We distinguish between the following operational steps:

- Operational step for tagging
- Operational step for untagging

## <a id="_Toc229173700"></a>Integration

In work clearance management, the following stipulations have been added to [approvals](144-approvals.md) :

- The switching of an operational step is only possible if the assigned approval has been issued for the operational step\.
- An approval cannot be issued until the assigned operational step has been performed\.

 Note

Approvals can be assigned automatically based on operational steps\.

## <a id="_Toc229173701"></a>Prerequisites

In Customizing for Work Clearance Management you have defined the following under Operational Steps :

1. Under Define Operational Steps , you have defined which operational steps you want to use\.
2. Under General Settings , you have defined in which planning plant you use operational steps\.

## <a id="_Toc229173702"></a>Features

The progress in the [operational cycle](123-operational-cycle.md) is also displayed for each individual operational step\.

When you process an operational step, status PROC \(Processing\) is set automatically\. As soon as you have completed processing, status PROC \(Processing\) is revoked automatically\.

You can also assign operational steps to a [WCM\-relevant operation](110-operations.md) \.

## <a id="_Toc229173703"></a>Activities

1. Create a work clearance document with several items\.
2. Group the items for switching\. In other words, assign both an operational step for tagging and an operational step for untagging to each item\.
3. When you set status PREP \(Prepared\) for the work clearance document, the system generates the required operational steps\.

 Note

Once the steps have been generated, only these steps can be extended\.You can assign further items to these steps\. However, it is not possible to add new steps to the work clearance document\.
