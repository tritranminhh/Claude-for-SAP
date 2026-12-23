# Classic Work Clearance Management
Source: SAP S/4HANA 2025 FPS01 – PM-WCM

## <a id="_Toc229173552"></a>Purpose

Necessary work on technical objects, such as inspections, repairs, or preventive maintenance work, can only be executed once all the measures to ensure a safe working environment have been implemented\. These [safety measures](122-lockouttagout.md) can include, for example, [lockout/tagout](122-lockouttagout.md) , fire protection, and radiation protection\.

In lockout/tagout, for example, technical objects are isolated electrically or separated mechanically from other parts of the technical system while maintenance work or special tests are performed\. Work on these technical objects can then be performed safely\.

You can use the Work Clearance Management \(PM\-WCM\) component to control and monitor the safety measures\. You can ensure safe working conditions for the employees in your maintenance department, adhere to environmental protection regulations, and ensure the reliability of your technical systems\.

To ensure that the numerous safety conditions in the workplace are observed, work clearance management must be planned exactly and organized consistently\.

Safety in the workplace can be influenced by the following factors:

- Task type
- Technical specifications of technical systems
- Employee qualifications
- Organization within the maintenance department

If you use the Work Clearance Management component, you can ensure the following:

- Standardized process for enforcing safety measures

[Approvals](144-approvals.md) and status tracking

- Adherence to legal and in\-house safety standards
- Verification \(using change documents and time stamp for changes\)

 Note

Work Clearance Management requires a separate license\. For more information, please get in touch with your SAP Account Executive\.

## <a id="_Toc229173553"></a>Implementation Considerations

The use of the Work Clearance Management component is recommended in all companies where specific safety regulations apply\. These regulations can include laws on the maintenance of industrial health and safety standards and requirements for dealing with hazardous goods\.

However, the use of this component is also recommended for the following operational requirements:

- Your employees in plant maintenance work in a critical environment in which they are exposed to a high risk of accidents\. This can include high voltage, radioactivity, and gases\.
- Your employees have to work under diﬃcult conditions\. These can include restricted space or visibility, heat, noise and dust\.
- There are typical work\-related illnesses in your industry which necessitate special health and safety measures\.
- You must perform some work whilst the system is operative\.
- Eﬀective safety devices are not available for all technical systems\.
- You often use external personnel\.
- Other parts of the system must not be aﬀected under any circumstances\.

This component is typically used in the chemical, oil, gas, and utilities industries\.

## <a id="_Toc229173554"></a>Integration

Work Clearance Management is integrated in the Plant Maintenance \(PM\) component\. It is thereby possible to consider aspects of safety in the workplace in addition to the traditional tasks of planning work \(material planning, scheduling\)\. Not only must the diﬀerent tasks be planned exactly, but also how the aﬀected system parts can be processed safely\.

## <a id="_Toc229173555"></a>Features

The Work Clearance Management component is an open system with diﬀerent [WCM objects](111-wcm-object.md) and flexible Customizing\. The available functions include:

- Approving, scheduling, and controlling safety measures Bundling [orders](109-order.md) or [operations](110-operations.md) for collective safety measures

[Printing of shop papers](152-printing.md)
