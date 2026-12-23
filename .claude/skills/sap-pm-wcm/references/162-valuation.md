# Valuation
Source: SAP S/4HANA 2025 FPS01 – PM-WCM

## <a id="_Toc229173776"></a>Use

You can activate the valuation for WCM\-relevant orders so that the maintenance workers can decided themselves, whether safety measures must be implemented\.

For the valuation you must define explicitly for each [application](122-lockouttagout.md) whether it is necessary\.

If you work with [work permits](14-working-with-work-permits.md) , you must not activate valuation\.

## <a id="_Toc229173777"></a>Prerequisites

In Customizing for [Work Clearance Management](104-classic-work-clearance-management.md) you have defined the following:

You have activated the valuation in the application profile for the planning plant\.

You have defined which applications in the [WCM\-relevant order](109-order.md) must be valuated for the planning plant\.

## <a id="_Toc229173778"></a>Features

If the valuation is activated and the applications are defined, then every WCM\-relevant order must be valuated, that is, you must specify during the processing of a WCM\-relevant order whether or not it is necessary for each application\.

As soon as at least one application is valuated, the order is solely WCM relevant\.

During the valuation the system checks whether you are authorized to valuate the application\. It also documents who performs the valuation at what time\.

You can change a valuation until " [Release for execution](109-order.md) " \(status EXEC – Released for execution \) is issued\.

As soon as you have valuated all the applications, the system sets the status VAL \( Valuated \) in the WCM\-relevant order\. The valuation is the basis of the “Released for execution”, that is, the applications valuated with Yes are mandatory\.

## <a id="_Toc229173779"></a>Activities

[Activate](161-activation-of-work-clearance-management-for-orders.md) work clearance management for the order\.

The order is now WCM\-relevant and the Valuation pushbutton is displayed\. Choose Valuation\.

This takes you to the dialog box with the applications to be valuated\.

When you have valuated all the applications, the system sets the status VAL \( Valuated \)in the WCM\-relevant order: No application required

The Release for execution pushbutton appears in the order and you can set the status EXEC \( Released for execution \)\. At least one application required

[Standard model](106-standard-model.md)

A work clearance application must be assigned to the WCM\-relevant order, and this work clearance application must have the [approval status](144-approvals.md) defined in Customizing\. Only then does the Release for execution pushbutton appear in the WCM\-relevant order and you can set the status EXEC \( Released for execution \)\.

[Enhanced model](107-enhanced-model.md)

A [work approval](112-work-approval.md) with the applications that were valuated withYesmust be assigned to the WCM\-relevant order\. The work approval must have the approval status defined in Customizing\. Only then does the Release for execution pushbutton appear in the WCM\-relevant order and you can set the status EXEC \(Released for execution\)\.

Perform the work on site\.

Set the status WOCO \(Work Completed\) for the WCM\-relevant order\.

The following figure illustrates the procedure described above and which statuses are set:

## Statuses and Their Meaning

| Status | Description |
|---|---|
| WOCO | The work for the WCM\-relevant order is completed\. |
| CLSD | The WCM object is closed\. |
| VAL | The WCM\-relevant order is valuated\. |
| EXEC | The WCM\-relevant order is released for execution, that is, the work can start\. |
| WCM | Work clearance management is activated for the order |
| TECO | The order is technically completed |
| PREP | The WCM object is prepared |