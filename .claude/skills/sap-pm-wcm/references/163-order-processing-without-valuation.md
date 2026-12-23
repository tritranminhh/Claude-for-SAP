# Order Processing Without Valuation
Source: SAP S/4HANA 2025 FPS01 – PM-WCM

## <a id="_Toc229173781"></a>Purpose

The following steps describe an example of a process in order processing without [valuation](162-valuation.md) \. Here, a [lockout/tagout](122-lockouttagout.md) is executed using the [standard model](106-standard-model.md) \.

## <a id="_Toc229173782"></a>Process Flow

![diagram](images/163-order-processing-without-valuation-img1.png)

Notifying a maintenance requirement

This can be performed manually using a malfunction report or automatically using a SCADA system in the control room, or by using deadline monitoring of maintenance plans in preventive maintenance\.

Creating and planning an order

You plan the activities and resources required, create a cost estimate, and perform scheduling\. If the tasks to be performed require lockout/tagout, you must [activate work clearance management](161-activation-of-work-clearance-management-for-orders.md) for the [order](109-order.md) \.

Create [WCM objects](111-wcm-object.md) and tagging

You create the necessary [work clearance application](114-work-clearance-application.md) using the corresponding [Operational WCD](118-operational-wcd.md) \.

You switch the technical object using the Operational WCD and confirm the execution of the tagging in the work clearance application\.

Issue " [Release for execution](109-order.md) " in the WCM\-relevant order

When all the prerequisites for issuing the "release for execution" are fulfilled, the Release for Execution pushbutton appears in the WCM\-relevant order\. You can now set the status EXEC \(Released for Execution\) for the WCM\-relevant order\.

Executing the work and confirming its completion

During and after the completion of the work, you confirm the resources required \(for example, materials, times, and external services\) and technical findings\. You confirm the completion of the work with the status WOCO \( Work completed \)\.

Close WCM objects and untagging

As soon as you have closed the work clearance application, the Operational WCDs can be untagged, that is you can untag the technical objects\.

Then close the Operational WCD\.

Completing a WCM\-relevant order and copying to an order history

After technical completion, the business completion is performed with settlement of the WCM\-relevant order\. The WCM\-relevant order is then copied into the order history, where it is available for evaluations in the SAP component Plant Maintenance Information System \(PM\-IS\)\.

The following graphic is a schematic representation of this process: You can also see here which statuses are set\.

![diagram](images/163-order-processing-without-valuation-img2.png)

## Statuses and Their Meaning

| Status | Description |
|---|---|
| WOCO | The work for the WCM\-relevant order is completed\. |
| CLSD | The WCM object is closed\. |
| EXEC | The WCM\-relevant order is released for execution, that is, the work can start\. |
| WCM | Work clearance management is activated for the order\. |
| ETG | The Operational WCD is tagged\. |
| EUG | The Operational WCD is untagged\. |
| UNT | The Operational WCD is untaggable\. |
| TECO | The order is technically completed\. |
| PREP | The WCM object is prepared\. |