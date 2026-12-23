# Definition of Event Parameters (BOR)
Source: https://help.sap.com/docs/ABAP_PLATFORM_NEW/a602ff71a47c441bb3000504ec938fea/4f380236bd13553fe10000000a421937.html?locale=en-US&version=202510.001

## Use

You define event parameters to supplement the [system event parameters](https://help.sap.com/docs/ABAP_PLATFORM_NEW/a602ff71a47c441bb3000504ec938fea/4f3def9670421617e10000000a42189b.html?locale=en-US&version=202510.001). The event parameters are displayed as event container elements and you use them in [binding definitions](335-definition-of-binding.md) between the event container and the task or workflow container.

## Integration

There are two different types of data type reference for event parameters:

- ABAP Dictionary reference
- Object type reference

**Activity**

To create event parameters for an event, position the cursor on the event ID and select **Parameters**.

When you create an event parameter whose data type reference can be specified by an ABAP Dictionary table field, you should always have the system propose the relevant table fields.

Answer YES to the question **Create with ABAP Dictionary field proposals?**

If you want to create an event parameter with an object type reference, you cannot use field proposals. Answer the question with NO.
