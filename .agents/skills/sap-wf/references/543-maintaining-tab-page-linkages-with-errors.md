# Maintaining Tab Page Linkages with Errors
Source: https://help.sap.com/docs/ABAP_PLATFORM_NEW/a602ff71a47c441bb3000504ec938fea/4f27d436c5f75887e10000000a42189b.html?locale=en-US&version=202510.001

## Use

If an error occurs within an event receiver, this error can cause the event data to be lost and prevent the receiver from starting. To enable the event to be delivered again after an error, the event data can be entered into the event queue.

## Integration

This tab page is maintained within [administration of the event queue](538-managing-event-queues.md).

## Features

Those event linkages for which there are events stored temporarily because of errors, or which have an error status are displayed in the overview.

Temporarily stored events can be initiated again by selecting a linkage and then starting the delivery (function ). You can specify whether you want to deliver one event or all events (indicator **Only Deliver One Event**).

The option of delivering a **single event** is intended to save resources in the event of another error. Irrespective of that, events can be redelivered **immediately** or by the event queue **background job**. The [background job](541-maintaining-tab-page-background-jobs.md) must be active for this.

The linkage between event and receiver can be set to **No errors** status by selecting the symbol for the linkage with errors in the column **Status of linkage**.

Events can be deleted from the list **Linkages with Errors** using **Events**. This always deletes all events. The indicator **Only Deliver One Event** is not evaluated.

The function is available in the application toolbar to delete individual events.

## Activities

You can access administration of the event queue by choosing **Tools** → **Business Workflow** → **Development** → **Administration** → **Event Manager** → **Event Queue**.
