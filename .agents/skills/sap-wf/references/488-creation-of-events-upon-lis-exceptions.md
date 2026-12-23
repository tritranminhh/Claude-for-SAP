# Creation of Events upon LIS Exceptions
Source: https://help.sap.com/docs/ABAP_PLATFORM_NEW/a602ff71a47c441bb3000504ec938fea/4f3e441842101a50e10000000a42189b.html?locale=en-US&version=202510.001

## Use

The processing following an exceptional situation defined as an
**exception** recognized by the Early Warning System can be undertaken by a workflow. This
**exception** must trigger an event entered as a triggering event of a workflow.

## Integration

The Early Warning System uses the key figures of the Logistics Information System (LIS). The Early Warning System enables you to select and check weak points within Logistics. The Early Warning System enables you to search for exceptional situations, thus helping you to recognize and rectify potential problems at an early stage.

You define the exceptional situation as
**Exception** within the Early Warning System. An
**exception** consists of the specification of characteristics and/or characteristic values (such as vendor, material) and conditions. Conditions can be created as threshold values (such as materials/vendors with an order value greater than 5000), as trends (such as a positive trend in the order value) or as planned/actual comparisons.

For more information on the LIS and the Early Warning System choose
**Logistics** → **Logistics (General)** → **Logistics Information System** → **Early Warning System: Overview**.

## Prerequisites

This function is not available in a technology system.

## Features

The assignment between an
**exception** and a business object type/event must be maintained in a system table. Then the system creates the event when an
**exception** is recognized.

In conjunction with the event creation, the system fills the event container with the following information about the exception at runtime:

- The characteristic values when the
  **exception** was triggered
- The key figures when the
  **exception** was triggered

To enable you to define a binding, with which this information is brought from the event container to the workflow container, you must define the characteristics and key figures as event parameters for the event in the
**Business Object Builder**.

## Activities

You make entries in a
**control table** to define which
**LIS exception** is assigned to which object type/event.

You may also specify a function module with which operations can be performed on the event container. The system calls this function module before scanning the
[active type linkages](492-evaluation-and-maintenance-of-type-linkages.md) for possible receivers.

For more information, see
[Wizards for Event Creation](478-wizards-for-event-creation.md).
