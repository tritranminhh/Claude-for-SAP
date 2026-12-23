# Conflict Checks
Source: SAP S/4HANA 2025 FPS01 – PM-WCM

Isolation processes involve multiple operational steps such as tagging, testing, and untagging, often carried out simultaneously across diﬀerent isolation certificates for the same technical object\. To ensure safety, consistency, and compliance with defined operational requirements, the system performs conflict checks before allowing any status transition or operational change\. These checks evaluate whether the operational condition or operational type being applied contradicts the conditions already active in other isolation certificates or violates user\-defined control rules\.

The conflict\-checking framework consists of two key mechanisms:

- Rules\-Based Conflicts, which validate operational conditions and types against general system rules and user\-defined rules configured for each operational group and maintenance planning plant\. These checks ensure that operational combinations follow the safety logic defined through Customizing, and that no contradictory states are introduced during tagging or untagging activities\. For more information, see [Rules\-Based Conflicts](76-rules-based-conflicts.md)\.
- Operational Phase\-Based Conflicts, which ensure that isolation actions remain safe and stable throughout the operational phases of each item\. These checks prevent inconsistent or unsafe transitions when multiple isolation certificates interact with the same technical object in overlapping phases, particularly during conditions such as Plan to Tag, Print Tag, Plan to Test, Print to Test Tag, and Plan to Untag\. For more information, see [Operational Phase\-Based Conflicts](77-operational-phase-based-conflicts.md)\.

Together, these conflict checks play a critical role in safeguarding the isolation workflow\. They ensure that operational transitions proceed only when the defined rules and current operational states are fully aligned\. If a conflict is detected, whether through rules\-based logic or operational phase\-based validation, the system blocks further processing until the issue is resolved, thereby maintaining the integrity and safety of the isolation process\.
