# Validating Implementation of Safety Precautions
Source: SAP S/4HANA 2025 FPS01 – PM-WCM

## <a id="_Toc229173375"></a>Context

You can edit the safety precautions in various phases of the work permit life cycle, except when the work permit has been submitted for approval or when it has been changed to inactive\.

  Example

As part of the work in a confined space, a *Hole Watch *\(a confined space attendant\) is often required to monitor the safety of the situation\. This requirement must be put in place before the work permit has been printed, whereas *Fire Extinguisher is Required *is a measure to be implemented only before the work permit has been handed out\. There are optional measures such as *Clear Work Center *and *Pack up Equipment *to restore the plant to safe and secure conditions\. They are not required to be implemented until the job execution has been complete\.

You can control when a safety precaution must be implemented using the settings for Action Blocked \(*No Blocker*, *Blocks Printing of Final WP and Final SC*, *Blocks Work Permit Handout*\) in the Customizing activity Assign Safety Precautions \(*Work Permit*, *Safety Certificate*\)\. If the option *Blocks Printing of Final WP and Final SC *has been selected for a safety precaution, you need to implement that precaution in the respective record before the work permit is moved to the printing phase\.

The safety precautions that do not need to be implemented can be added as informative messages\. This is controlled by the checkbox Safety Precaution is implementable flag\. The entries for which this checkbox has not been selected are labelled as Not Applicable\.

The following procedure explains how to implement the safety precautions recorded in your work permit and the safety certificate\.

## <a id="_Toc229173376"></a>Procedure

1. On the Safety Requirements tab in your work permit \(or the Safety Precautions tab in the safety certificate\), mark the *Set Implementation Status *checkbox after the safety precaution has been implemented\.
2. \(Optional\) If you want to leave any comments, add them in the Comments box\.

 Note

For a safety precaution with the status Safety Precaution is implementable, comments can be updated only until its implementation status has been set\. The safety precaution with the implementation status Not Applicable allows you to update the comments until the work permit has been submitted for approval\.

1. Choose Save\.

## <a id="_Toc229173377"></a>Results

The safety precaution is marked as Implemented if its implementation status has been set, otherwise it is marked as Not Implemented\. The name of the user, the time of the update, and the comments \(if added\) are displayed\.

 Note

When a work permit is created with reference to a work permit template, the new work permit inherits the safety precautions added in the reference template\. If the safety precaution entries are diﬀerent for your work permit type and work permit template type in the Customizing settings, then you cannot implement those entries which are not part of the work permit type configuration, though you can view them in the Safety Precautions section of your work permit\.
