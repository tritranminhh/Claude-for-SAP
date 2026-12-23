# Managing Event Queues
Source: https://help.sap.com/docs/ABAP_PLATFORM_NEW/a602ff71a47c441bb3000504ec938fea/4f244b52b4a118c5e10000000a421937.html?locale=en-US&version=202510.001

## Use

You can use the event queue to delay the starting of receivers reacting to a triggering event. To achieve this, the receivers are stored in a temporary memory.

> **Note**
>
> Only those receivers whose linkages were active when the event occurred can be stored. The event queue does not allow you to store the event itself in order to determine the active linkages later.

This means that the system load caused by a large number of events being created can be spread over a longer time period (which can be set by the workflow system administrator). This combats the
**threat of system overload**.

> **Note**
>
> This is achieved by the transactional RFCs for starting the receivers not being called immediately, but after a time delay and in small numbers.
> Using the event queue therefore delays the calling of the receivers.

The event queue can also be used to store events that have
**errors temporarily**.

## Prerequisites

The event queue can only be used for linkages if these linkages are appropriately classified.

The indicator
**Enable event queue** in
[type linkage maintenance](492-evaluation-and-maintenance-of-type-linkages.md) can be used to do this. You can also set this indicator during linkage definition when displaying the properties of the linkage.

## Features

**Functions on the application toolbar**

- This function can be used to assign the administration data to a transport request.
- All events created correctly are logged in the
  [event trace](496-event-trace.md) irrespective of whether potential receivers exist.
- The
  [event queue browser](544-event-queue-browser.md) can be used to view the contents of the event queue.
- This report can be used to delete entries from the event queue.

**Overview Tab**

When you start event queue administration, the tab page
**Overview** is activated. This tab page shows all the statuses of the settings that can be made on the other tab pages. It also shows the current content of the event queue and other statistics.

**Other tab pages**

The following tab pages are available for the actual administration:

|  |  |
| --- | --- |
| **Tab Page** | **Function** |
| [Basic Data](539-maintaining-tab-page-basic-data.md) | The administrator and the error feedback behavior are maintained here. |
| [Activation](540-maintaining-tab-page-activations.md) | The event queue is activated here. |
| [Background Job](541-maintaining-tab-page-background-jobs.md) | The event queue is read at regular intervals by a background job. |
| [Event delivery](542-maintaining-tab-page-event-deliveries.md) | The event delivery specifies how the event receivers are to be started. |
| [Linkages with Errors](543-maintaining-tab-page-linkages-with-errors.md) | Those event linkages for which there are events stored temporarily because of errors, or which have an error status are displayed here. |

## Activities

You can access administration of the event queue by choosing
**Tools** → **Business Workflow** → **Development** → **Administration** → **Event Manager** → **Event Queue**.
