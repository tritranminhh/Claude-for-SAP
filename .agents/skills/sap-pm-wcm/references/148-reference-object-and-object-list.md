# Reference Object and Object List
Source: SAP S/4HANA 2025 FPS01 – PM-WCM

## <a id="_Toc229173728"></a>Use

You can enter a reference object in a [WCM object](111-wcm-object.md)\. This can be either a functional location or equipment\. However, it is not possible to enter both\.

## <a id="_Toc229173729"></a>Prerequisites

The reference object must be included as a component in the installation structure of the Plant Maintenance \(PM\) component\.

## <a id="_Toc229173730"></a>Key Features

The location data is derived from the master record of the reference object in the WCM object\.

You can use the optional [“reference object” check](130-check-reference-object.md) to check whether a technical object to be switched is already the reference object of an active lockout/tagout\.

You can enter further technical objects in an object list\. This is particularly advisable, if, for example, border armatures are defined and tagged for a [lockout/tagout](122-lockouttagout.md)\. In this case, the object list can contain the list of all tagged components \(therefore, also those which are within the border armature\)\.

If an object list exists for a reference object of a WCM object, you cannot change the reference object in the WCM object\. If there is an active lockout/tagout for a reference object, this is highlighted\.

You can specify that approvals are assigned to a WCM object automatically when the status PREP \(Prepared\) is set\.

 Note

In Customizing, you can specify an approval determination based on the reference object\.
