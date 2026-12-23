# Operational Cycle of an Item
Source: SAP S/4HANA 2025 FPS01 – PM-WCM

The operational cycle describes the complete sequence of actions for lockout/tagout activities related to items listed in an isolation certificate\. It covers all phases required to isolate and restore equipment safely\.

The operational cycle of an item is divided into the following phases:

- Tagging phase
- Testing phase
- Untagging phase

During the operational cycle, each isolation item progresses through several statuses within these phases in a defined sequence\. For more information see, [Processing Status of an Item](74-processing-status-of-an-item.md)\.

The first status in each phase indicates the notification of an activity, meaning the change of an operational condition or type:

- Plan to Tag
- Plan to Test
- Plan to Untag

If a tag is printed, the status confirming the printing is assigned:

- Print Tag
- Print Test Tag

The last status confirms the execution of the activity on site:

- Tagged
- Testing Completed
- Untagged

The following operational cycles are possible:

- Tagging Cycle with testing phase \- Includes tagging, testing, and final untagging phase
- Tagging Cycle without testing phase \- Includes tagging and final untagging phase
- Test Cycle \- Includes tagging and testing phase

You can further reduce the operational cycle by maintaining the settings in Automate Operational Cycle section in the Customizing activity Define Isolation Certificate Types\. You can skip the intermediate steps such as Planned Tagging and Print Tag in Tagging Phase, Planned Testing and Print Test Tag in Testing Phase, and Planned Untagging in Untagging Phase\.

In such cases, the processes for these statuses are executed in the background\. For the minimum setup, only the statuses confirming the execution of activities on site must be maintained\.

Progress in the operational cycle is displayed at both the item level and the header level of the isolation certificate:

- If all items have the same operational status, this status is displayed in the header\. The processing status of the isolation certificate header is determined by and directly related to the processing status of its items\. For more information, see [Processing Status of Isolation Certificate](68-processing-status-of-isolation-certificate.md)\.
- If any conflict was ignored during a status transition, this is displayed in the header against Conflict Status\.

## <a id="_Toc229173466"></a>Prerequisites

To initiate the operational cycle of an item, the isolation certificate must have the status PREP \(Prepared\)\.

## <a id="_Toc229173467"></a>Process Flow

The system performs checks and simulations for each operational step\. For more information, see [Conflict Checks](75-conflict-checks.md)\.

You can change the untagging condition or testing condition of an item until you enter the respective phase\. However, once the activity is notified, the condition is automatically frozen\.
