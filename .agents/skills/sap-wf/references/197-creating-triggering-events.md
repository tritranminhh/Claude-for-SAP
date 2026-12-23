# Creating Triggering Events
Source: https://help.sap.com/docs/ABAP_PLATFORM_NEW/a602ff71a47c441bb3000504ec938fea/4f30e31b847b18c5e10000000a42189e.html?locale=en-US&version=202510.001

## Procedure

You maintain the triggering
events on the tab page
**Triggering Events**.

1. Identify the event by specifying its object type category, its object type, and its instance ID. The event must be defined for this object type.

   > **Note**
   >
   > If you are looking at a task in display mode, whose original system is not the current system, you can create additional triggering events. This creates an extension of the task definition.
2. To activate the type linkage, select
   in the column
. Active type linkages are denoted by
.
3. To define the binding from the event container, select the relevant event line and choose
. For more information, see
   [Binding Definitions from Event Container](339-binding-definitions-from-event-container.md).
4. Select the triggering event and choose
. The properties of the type linkage are displayed and can be changed.

## Result

The workflow system creates an appropriate
type linkage. For more information on linkage transport, see
[Transport and Client Copy](614-transport-and-client-copy.md).

> **Note**
>
> If an error occurs when a task or workflow is started with an event, the standard procedure is for the system to deactivate the type linkage to avoid any follow-on errors. At the same time, the system sends an e-mail to the workflow system administrator. You can change this procedure for the event in its properties or adapt the standard procedure in
> [event queue administration](538-managing-event-queues.md).
