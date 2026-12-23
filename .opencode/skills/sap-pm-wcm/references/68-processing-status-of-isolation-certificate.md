# Processing Status of Isolation Certificate
Source: SAP S/4HANA 2025 FPS01 – PM-WCM

An isolation certificate goes through a set of processing statuses that diﬀer from those used for work permits and safety certificates\. This section explains the processing statuses that indicate each phase of an isolation certificate's progression\.

The following table describes the various processing statuses for an isolation certificate in their sequential order\.

| Processing Status | Description | System Status |
|---|---|---|
| Planning and Preparation | When the isolation certificate is created, the processing status changes to *Planning and Preparation*\. | CRTE \(Created\) |
| Prepared | When the isolation certificate is submitted for approval, the processing status changes to *Prepared*\. Note: If you revoke the isolation certificate after its submission, the processing status changes back to *Planning and Preparation*\. | PREP \(Prepared\) |
| Under Processing | When one or more items in an isolation certificate are still undergoing activities such as tagging, testing, or untagging, the processing status changes to *Under Processing*\. | PREP \(Prepared\) |
| Tagging Planned | When the tagging activities for all the isolation items have been planned, the processing status of the isolation certificate header changes to *Tagging Planned*\. | PREP \(Prepared\) |
| Tag Printed | When the isolation tags required for the all items have been printed, the processing status changes to *Tag Printed*\. | PREP \(Prepared\) |
| Fully Tagged | When all required isolation tags have been applied to all the items, the processing status changes to *Fully Tagged*\. | PREP \(Prepared\) |
| Test Tag Planned | When the test tagging activities are prepared and planned for all the items, the processing status changes to *Test Tag Planned*\. | PREP \(Prepared\) |
| Test Tag Printed | When the required test tags are generated and printed for all the items as part of the isolation process, the processing status changes to *Test Tag Printed*\. | TEST \(Test Cycle\) |
| Testing Completed | When the required testing activities for the all items have been completed, the processing status changes to *Testing Completed*\. | PREP \(Prepared\) |
| Untagging Planned | When the actions required to remove tags from all the items have been planned, the processing status changes to *Untagging Planned*\. | PREP \(Prepared\) |
| Fully Untagged | When all isolation tags and test tags have been removed from all the items, the processing status changes to *Fully Untagged*\. | UNT \(Untaggable\) |
| Closed | When the isolation certificate is closed, the processing status changes to *Closed*\. | CLSD \(Closed\) |
| Cancelled | When the isolation certificate is cancelled, the processing status changes to *Cancelled*\. Note: If the processing status of the header of the isolation certificate is *Under Processing*, you cannot cancel the isolation certificate\. | REJC \(Rejected\) |
| Marked for Deletion | When the isolation certificate is set for deletion, the processing status changes to *Marked for Deletion*\. Note: You can set the deletion flag when the isolation certificate is in *Created*, *Cancelled*, or *Closed* status\. You can also reset the deletion flag, if required\. | DLFL \(Deletion Flag\) |
