# Evaluation and Maintenance of Type Linkages
Source: https://help.sap.com/docs/ABAP_PLATFORM_NEW/a602ff71a47c441bb3000504ec938fea/4f3dfe6bf0f91616e10000000a42189b.html?locale=en-US&version=202510.001

## Use

The type linkage describes the assignment of a receiver function module and a receiver type to a particular combination of **object type** and **event**.

A type linkage must be created if the system is always to react to an event of a particular object type. The type linkages are evaluated at runtime by the event manager.

The event receiver should define a type linkage using a function module provided.

> **Note**
>
> If events are used in SAP Business Workflow (as triggering and terminating events, for wait steps), the entries required are made by the workflow system.
> If you enter an event as a triggering event of a workflow, for example, the following entries are made automatically:
> - Object type and event ID
> - Workflow to be started as receiver type
> - Function module `SWW\_WI\_CREATE\_VIA\_EVENT` as Consumer Function Module

## Integration

**Transport and client copy**

Type linkages are client-dependent and are written automatically into a Customizing transport request if the client is configured (in table `T000`) for changes to be recorded automatically. All entries are then transported including activation indicators.

In the case of client copy, you should ensure that the type linkages are copied into the target client, but are always deactivated in the target client.

The activation indicator of each individual type linkage is only copied with client copy if explicitly requested (parameter option for copying tables of class A).

**Process Flow**

The event manager begins the evaluation of the active type linkages when it is notified of the ID of a created event. For event handling to take place, either the event created and its triggering object type or the event created and a supertype of the triggering object type must be entered for the type linkage.

![diagram](images/492-evaluation-and-maintenance-of-type-linkages-img1.png)

If the event manager finds a type linkage for the event created, the following processing steps take place:

1. If a receiver type function module is entered, it is called to determine the receiver type.
2. If a check function module is entered it is called. If its execution terminates with an exception, the linkage is not executed.
3. The receiver function module is called with the parameters **event**, **receiver type**, and **event container**.

If an error occurs within the function module `SWW\_WI\_CREATE\_VIA\_EVENT` (task missing or has errors, problems with tRFC), a mail is sent to the workflow system administrator.

## Features

**Type linkage data**

The following fields are available in the type linkage table:

- Object type and event ID

  > **Note**
  >
  > Object type and event must be defined in the **Business Object Repository**.
- Receiver type
- Receiver function module
- Check function module (optional)
- Receiver type function module (optional)
- Indicator: **Type linkage activated**

  If this indicator is set, the type linkage is evaluated by the event manager.
- Indicator: **Enable event queue**

  This indicator is only evaluated if the [event queue is active](540-maintaining-tab-page-activations.md).

  If the indicator is set, the event receiver is started via the event queue. If the indicator is not set or the event queue is not active, the receiver is started immediately.
- **Behavior if error feedback**

  The system presetting maintained on the [tab page Basic data](539-maintaining-tab-page-basic-data.md) in event queue administration can be adopted or revised.
- **Receiver status**

  The status of the event receiver affects the starting of the receiver. In general, the receiver linkage must be active to start the receiver. The status of the receiver linkage has the following effects:

  - **No errors**

    If the receiver linkage has the status **no errors**, the receivers are started by the system. They can be started directly or via the event queue.
  - **Erroneous**

    If the receiver linkage has the status **errors**, the receiver is not started immediately, but is put into the event queue automatically instead. There the entry is assigned the status "**waiting because of error**". So, the receiver is not started, but there is the option of restarting the receiver after the error has been removed. Triggered events are therefore not lost even if the linkages have errors. The event receivers can be started again using the [tab page Linkages with errors](543-maintaining-tab-page-linkages-with-errors.md).

**Type linkage maintenance**

You have to define and process the type linkages manually if:

- You use event control within your own separate developments.
- You want to analyze the entries made by the workflow system.
- You want to add a check function module at a later date.
- You want to activate a type linkage that is not controlled by the workflow.
- You want the events of a particular type linkage to use the [event queue](538-managing-event-queues.md).

The maintenance of the type linkages within SAP Business Workflow is otherwise catered for by the workflow system.

You can create a type linkage using the following function module:

```
`SWE_EVENT_REC_TYPE_ENTER`
```

APIs are also available for processing individual fields of a type linkage.

| Function Module Name | Explanation |
| --- | --- |
| `SWE\_EVENT\_REC\_TYPE\_CHECK\_FB` | Changing the check function module for the event receiver |
| `SWE\_EVENT\_REC\_TYPE\_DISABLE` | Deactivating a type linkage |
| `SWE\_EVENT\_REC\_TYPE\_ENABLE` | Activating a type linkage |
| `SWE\_EVENT\_REC\_TYPE\_FB` | Changing the receiver function module |
| `SWE\_EVENT\_REC\_TYPE\_GET\_FB` | Changing the receiver type function module |
| `SWE\_EVENT\_REC\_TYPE\_GLOBAL` | Setting a global event linkage |
| `SWE\_EVENT\_REC\_TYPE\_NOT\_GLOBAL` | Deleting a global event linkage |
| `SWE\_EVENT\_REC\_TYPE\_READ` | Reading a type linkage |

Use the following function module to delete a type linkage:

```
`SWE_EVENT_REC_TYPE_DELETE`
```

> **Note**
>
> If you create type linkages, ensure that you delete them again when they are no longer expected.

## Activities

To maintain the type linkages, choose **Tools** → **Business Workflow** → **Development** → **Administration** → **Event Manager** → **Type Linkages**.

The overview displays the existing type linkages with details of object type, event, and receiver type.

Choose **Edit** → **New Entries** to add new type linkages.

Choose **Goto** → **Details** to change type linkages.
