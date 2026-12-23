# Processing Status of an Item
Source: SAP S/4HANA 2025 FPS01 – PM-WCM

Each item within an isolation certificate follows its own lifecycle, represented by a series of processing statuses\. These statuses indicate the current stage of the lockout/tagout procedure, including tagging, testing, and untagging activities for the individual isolation point\. The item\-level processing statuses provide visibility into where the item is within the overall isolation process\.

The following table describes the various processing statuses for an isolation item in their sequential order\.

| Processing Status | Description | System Status |
|---|---|---|
| In Planning | When an item is added to the isolation certificate during its creation, the item's processing status is set to *In Planning*\. | ITG \(Initial Status\) |
| Plan to Tag | When the tagging activities for the isolation item have been planned, the processing status changes to *Plan to Tag*\. | BTG \(Begin Tagging\) |
| Print Tag | When the tag required for the isolation item is ready to be generated or printed, the processing status changes to *Print Tag*\. | PTAG \(Tag Printed\) |
| Tagged | When the physical tag has been applied to the isolation item, the processing status changes to *Tagged*\. | ETG \(Tagged\) |
| Plan to Test | When the testing activities for the isolated item have been scheduled, the processing status changes to *Plan to Test*\. The associated work permit needs to be in testing prior to moving the isolation items to testing\. | BTUG \(Begin Test Untagging\) |
| Print Test Tag | When the test tag for verification activities is ready to be printed, the processing status changes to *Print Test Tag*\. | PTST \(Test Tag Printed\) |
| Testing Completed | When the required testing or verification for the item is completed, the processing status changes to *Testing Completed*\. | ETUG \(Temporarily Untagged\) |
| Plan to Untag | When the untagging activity for the item is planned, the processing status changes to *Plan to Untag*\. | BUG \(Begin Untagging\) |
| Untagged | When the isolation tag has been removed and the item is restored to its normal state, the processing status changes to *Untagged*\. The work permit needs to be printed prior to handing it out\. Note: An isolation certificate cannot be handed out\. | EUG \(Untagged\) |
