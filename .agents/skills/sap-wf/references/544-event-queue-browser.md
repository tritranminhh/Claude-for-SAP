# Event Queue Browser
Source: https://help.sap.com/docs/ABAP_PLATFORM_NEW/a602ff71a47c441bb3000504ec938fea/4f27d15dc5f75887e10000000a42189b.html?locale=en-US&version=202510.001

## Use

The event queue browser displays not only the current content but also a history of the content of the event queue an. This is dependent on the selection criteria chosen.

Event container, event trace and workflow log can be displayed from the selected list. Events not yet delivered can also be delivered directly.

## Integration

Which events are written into the event queue is defined in the
[administration environment](538-managing-event-queues.md) of the event queue.

## Features

![diagram](images/544-event-queue-browser-img1.png)

**Selection Area**

In the selection area you can select events for display in the browser.

If you restrict the search range, the symbol
appears next to the pushbutton
**Standard Criteria**.

You can "fine-tune" the selection via the pushbutton
**Further Criteria**. The symbol
appears here too if you enter selection criteria.

**Selected list**

The list is refreshed automatically every time the selection conditions are changed. An event can be displayed from the list by double-clicking. The general event data and the event container are displayed.

**Functions on the application toolbar**

- The selected event is displayed.
- The selected event is delivered, that is, it is provided to the relevant receiver.
- All events created correctly are logged in the
  [event trace](496-event-trace.md) irrespective of whether potential receivers exist.
- This function takes you to the
  [work item display](64-work-item-display-standard-view.md) of the work item operating as receiver of the selected event.

> **Caution**
>
> You can only go to the work item display if the event has been written into the event trace.

## Activities

You can access the event queue browser by choosing
**Tools** → **Business Workflow** → **Development** → **Utilities** → **Events** → **Event Queue Browser**.
