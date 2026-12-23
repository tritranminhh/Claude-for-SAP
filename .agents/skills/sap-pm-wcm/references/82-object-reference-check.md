# Object Reference Check
Source: SAP S/4HANA 2025 FPS01 – PM-WCM

The object reference check identifies whether a technical object listed in the isolation certificate is already referenced as the main technical object in another isolation certificate\. This check provides visibility into the object’s usage across certificates and helps maintain clarity in isolation planning\. It is purely informative and does not influence operational processes or system actions\.

## <a id="_Toc229173489"></a>Use

This check is available in the Items section of the isolation certificate\. When adding or editing isolation items, the system performs this validation to highlight any existing references of the technical object in other isolation certificates\.

You can enable this verification by selecting the Object Reference Check checkbox in the Customizing activity Maintain Permit to Work Profile for Planning Plant\.

## <a id="_Toc229173490"></a>Behavior

- If the technical object is already used as the main object in another isolation certificate, the system displays an informational message indicating this reference\.
- If no such reference exists, the item is simply added without additional notifications\.

## <a id="_Toc229173491"></a>Purpose

The object reference check supports:

- Clear visibility of technical object usage across isolation certificates
- Accurate and consistent isolation planning
- Improved transparency for teams coordinating isolation activities
