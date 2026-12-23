# Operational Phase\-Based Conflicts
Source: SAP S/4HANA 2025 FPS01 – PM-WCM

## <a id="_Toc229173476"></a>Use

Operational phase\-based conflict ensures that isolation activities for the items are carried out only when the operational condition or type does not conflict with conditions already active in other isolation certificates within the same operational group and the maintenance planning plant\.

This situation typically occurs when:

- Multiple isolation certificates require diﬀerent operational conditions for the same technical object during overlapping phases\.
- The system detects that the operational condition for one operation conflicts with an existing condition already logged for another operation\.

 Note

An operational phase\-based conflict always occurs when an item is in any of the following unstable states such as Plan to Tag, Print Tag, Plan to Test, Print to Test Tag, and Plan to Untag\.

No special authorization is provided to bypass or ignore this conflict\. When this conflict occurs, you cannot proceed with the status transition of the item\. Until you resolve the conflict, you will not be able to continue with the isolation certificate\.

## <a id="_Toc229173477"></a>Activities

You can define the settings for the operational phase\-based conflicts in the Customizing activity Maintain Permit to Work Profile for Planning Plant\. You can configure how operational phase\-based conflicts are checked, based on the options available in the Customizing activity:

- Select Not Required to skip the operational phase\-based conflict check\.
- Select Operational Condition Only to perform the conflict check considering only the operational condition\.
- Select Operational Condition and Type to perform the conflict check considering both the operational condition and the operational type\.

 Note

If Customizing for operational phase\-based conflict checking is enabled, the system will display operational phase\-based conflicts before any rules\-based conflicts appear\.

## <a id="_Toc229173478"></a>Example

There are three isolation certificates – IC 1, IC 2, and IC 3 with diﬀerent scenarios explaining the operational phase\-based conflict\. Scenario 1: Tagging with diﬀerent conditions

| Isolation Certificate | Item | Tagging Condition | Operational Group | Processing Status of an Item |
|---|---|---|---|---|
| IC 1 | Valve A | ON | Mechanical | Print Tag |
| IC 2 | Valve A | ON | Mechanical | Plan to Tag |
| IC 3 | Valve A | OFF | Mechanical | Plan to Tag |

This simplified example assumes that the operational group and operational type are the same\.

In this scenario, three isolation certificates \(IC1, IC2, and IC3\) are working on the same technical object, Valve A, within the same operational group belong to the same maintenance planning plant\.

- When you begin tagging *IC1* with the tagging condition *ON*, the system allows you to tag *IC2* because *IC2* also uses the *ON* condition\.

	- There is no conflict since both *IC1* and *IC2* move in the same direction with the same tagging condition\.
- When you try to tag *IC3* with the tagging condition *OFF*, the system identifies a conflict\.
	- Since *IC1* and *IC2* are already tagged with the tagging condition *ON*, the tagging condition *OFF* of *IC3* becomes contradictory\.

Because of this conflict, you can not proceed with *IC3*\. This prevents inconsistent tagging actions and ensures safe and uniform handling of the same object\.

Scenario 2: Tagging and Untagging Combination

| Isolation Certificate | Item | Tagging Condition | Untagging Condition | Current Operational Condition | Operational Group | Processing Status of an Item |
|---|---|---|---|---|---|---|
| IC 1 | Valve A | ON | OFF | OFF | Mechanical | Plan to Untag |
| IC 2 | Valve A | ON | OFF | ON | Mechanical | Plan to Tag |
| IC 3 | Valve A | OFF | ON | OFF | Mechanical | Plan to Tag |

- When you begin untagging *IC1* with the tagging condition *OFF*, the system evaluates other isolation certificates associated with the same item\.
	- There is no operational phase\-based conflict at this point because *IC1* is moving toward restoration with the *OFF* condition\.

- When you try to tag *IC2* with the tagging condition *ON*, the system identifies a conflict\.
	- IC1 is moving toward restoration with the tagging condition *OFF*, while *IC2* is moving towards the tagging condition *ON*\), which creates a contradictory direction\.

Because of this conflict, you cannot proceed with *IC2*\.This prevents unsafe or inconsistent actions during the restoration process\.

- When you tag *IC3* with the tagging condition *OFF*, the system allows it\.
	- *IC3*'s OFF condition aligns with *IC1*'s restoration movement, ensuring consistency and safe handling of the same object\.
