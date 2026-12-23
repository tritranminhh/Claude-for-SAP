# Rules\-Based Conflicts
Source: SAP S/4HANA 2025 FPS01 – PM-WCM

Rules\-based conflicts are checks that validate whether operational conditions and types assigned to the items comply with the user\-defined rules within an operational group and maintenance planning plant\. These rules prevent unsafe or contradictory

isolation states during tagging, testing, or untagging activities\.

## <a id="_Toc229173471"></a>Use

The system uses conflict rules to compare the current operational condition or operational type of an item with the operational condition or operational type to be tagged or untagged\. If the combination exists as per the user\-specific rules, the system reacts by issuing a note, warning, or error message\. If the combination does not exist, the system interprets this as an error\.

Operational conditions and types that are allowed to work together are defined for the maintenance planning plant and the operational group \(for example, mechanical or electrical\)\.

You can choose to define how the system should react to the conflict rules by maintaining the settings in the Customizing activity

Maintain Conflict Rules\.

These conditions and types must be assigned to operational groups in the Customizing activity Maintain Operational Data, before conflict rules can be defined\.

Rules\-based checks are essential for maintaining safety and consistency in isolation processes\. Key aspects of this check:

- When you initiate an operational cycle for an item, the system checks for conflicts and creates a record at the start of the operational phase if a change in its operational condition or type could cause issues with conditions in other isolation certificates\.
- The system checks conflicts against both general and user\-defined rules for tagging, untagging, and testing phase\.
- If the conflict is not resolved, the system prevents any further status transitions unless special authorization is provided to override the conflict\.
- When a conflict is ignored, the header of the isolation certificate is updated with updated with *Conflicts Ignored*\.

## <a id="_Toc229173472"></a>Structure

The system uses conflict rules to compare the current operational condition or type with the one to be switched, and displays the result\. Conflict rules can be general or user\-defined\.

General Conflict Rules

Under the general conflict rules, no specific definitions are required\. The system automatically treats any combination of diﬀerent operational types as a conflict\. Additionally, operational conditions have no influence on the conflict verification process, and it is also not possible to define asymmetrical rules\.

User\-Defined Conflict Rules

You can configure the user\-defined conflict rules in the Customizing activity Maintain Conflict Rules\.

Conflict rules are maintained for the maintenance planning plant and the operational groups \(for example, mechanical, electrical, or process\-related\)\. For each combination of operational conditions or types and their subsequent variations, you assign one of the following outcomes:

- *E \(Error\) *\- Not permitted
- *W \(Warning\) *\- Should prompt a warning and allowed with caution
- *N \(Note\) *\- Permitted

You can also configure to display notes by enabling the Display Notes for Rules\-Based Conflicts checkbox in the Customizing activity Maintain Permit to Work Profile for Planning Plant\. If the checkbox is enabled, the system will show *N \(Note\)*\. If it is not enabled, only *E \(Error\) *and *W \(Warning\) *will be displayed\.

 Note

If no rule is defined for a combination, the system interprets it as an error\.

When only tagging or untagging is performed, the system recognizes the unused condition as Not Applicable and does not trigger incorrect conflict validations\.

Once user\-specific rules are maintained, conflict verification is based on these rules instead of general rules\.

## <a id="_Toc229173473"></a>System Behavior

When tagging or untagging is executed, the system evaluates the operational condition or type being applied against the current condition of the item to ensure compliance with the defined conflict rules\.

If a conflict is detected, the system displays the appropriate message \(Error, Warning, or Note\) based on the defined rules\.

## <a id="_Toc229173474"></a>Example

Example of general conflict rules

If the current item's operational condition is *CLOSED *and the pre\-defined item having an operational condition *LOCKED*, and both having the same operational type and belongs to the same maintenance planning plant and the operational group, then this combination does not lead to a conflict\.

Example of user\-defined conflict rules

For user\-defined rules, if the current item’s operational condition is *CLOSED *and the predefined item’s condition is *LOCKED*, and a user\-defined rule specifies that the combination *LOCKED *and *CLOSED *should lead to a conflict, then the system will display a *Warning*\. If the same rule is configured to produce a *Note *instead of a warning, the system will display the note accordingly\.
