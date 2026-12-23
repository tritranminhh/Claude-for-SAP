# Order Processing with Approval Groups
Source: SAP S/4HANA 2025 FPS01 – PM-WCM

## <a id="_Toc229173787"></a>Use

The following steps describe a sample process in order processing at operation level with approval groups\.

If you work with [work permits](14-working-with-work-permits.md) , you must not activate work clearance management at operation level\. This means that order processing with approval groups is not possible\.

## <a id="_Toc229173788"></a>Prerequisites

In Customizing for [Work Clearance Management](104-classic-work-clearance-management.md) you have defined the following:

You have activated work clearance management at operation level in the application profile for the planning plant\. You have grouped [approvals](144-approvals.md) in an approval group\.

## <a id="_Toc229173789"></a>Features

You must assign an approval group to each [WCM\-relevant operation](110-operations.md) and valuate it, that is, specify explicitly for each approval whether it is mandatory or not\.

As soon as you have assigned an approval group to a WCM\-relevant operation, the [order](109-order.md) is automatically WCM\-relevant\.

During the valuation the system checks whether you are authorized to valuate the approvals\. It also documents who performs the valuation at what time\.

You can change a valuation until "Release for execution" \(status EXEC – Released for execution \) is issued for the respective WCM\-relevant operation\.

As soon as you have valuated all approvals in an approval group, the system sets the status VAL \( Valuated \) for all WCM\-relevant operations assigned to this approval group\.

The valuation is the basis for the "release for execution" of a WCM\-relevant operation, that is, the approvals valuated with "Yes" are mandatory\.

## <a id="_Toc229173790"></a>Activities

[Activate work clearance management for the order](161-activation-of-work-clearance-management-for-orders.md) \.

The order is now WCM\-relevant and the WCM Operations \(WCM\-relevant operations\) pushbutton is displayed\. Choose the WCM Operations pushbutton\.

The dialog box with the WCM\-relevant operations appears\.

Assign an approval group to each WCM\-relevant operation and valuate all approvals in this approval group\.

As soon as an approval group is valuated, the system sets the status VAL \( Valuated \) for all WCM\-relevant operations to which this approval group is assigned\.

When you have valuated all WCM\-relevant operations \(and all other prerequisites for issuing the "release for execution" are fulfilled\), the Release for Execution pushbutton appears in the order\. You can now set the status EXEC \( Released for Execution \) for the WCM\-relevant order\.

You must do the following for each WCM\-relevant operation:

If no approval is required, you can set the status EXEC \( Released for Execution \)\.

If at least one approval is required, you can only set the status EXEC when all required approvals are issued\. Perform the work on site\.

Confirm the completion of the work with the status WOCO \( Work Completed \)\.

After you have confirmed the completion of the work for all WCM\-relevant operations, the Work Completed pushbutton appears in the WCM\-relevant order\.

Set the status WOCO \( Work Completed \) for the WCM\-relevant order\.

The following figure is a schematic representation of the process described above\. You can also see here which statuses are set\.

![diagram](images/165-order-processing-with-approval-groups-img1.png)

## Statuses and Their Meaning

| Status | Purpose |
|---|---|
| WOCO | The work for the WCM\-relevant order or WCM\-relevant operation is completed\. |
| CLSD | The WCM object is closed\. |
| VAL | The WCM\-relevant operation is valuated |
| EXEC | The WCM\-relevant order or WCM\-relevant operation is released for execution, that is, the work can start\. |
| WCM | Work clearance management is activated for the order or operation |
| TECO | The order is technically completed\. |
| PREP | The WCM object is prepared\. |