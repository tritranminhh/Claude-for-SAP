# Event Creation
Source: https://help.sap.com/docs/ABAP_PLATFORM_NEW/a602ff71a47c441bb3000504ec938fea/4f3d0098f0f91616e10000000a42189b.html?locale=en-US&version=202510.001

## Use

Events are created when the relevant status change occurs. The event creation must be implemented by SAP or yourself, or catered for by appropriate table settings.

Usually, the event creation is implemented in the application programs for the events supplied by SAP.

**Customer-Specific Events**

You can also create additional events yourself for specific status changes, which are not provided by SAP in the standard version. The creation of these events is catered for by using table settings (see
[Using Linkages](491-using-linkages.md)).

## Features

When an event is triggered, the workflow system checks whether event receivers are entered in the active
type and the
instance linkages. If any are found, these receivers are called using the function module also located in the linkage table.

There are various ways in which events can be created:

> **Note**
>
> Not all of the options mentioned can be used to create events for ABAP classes.

|  |  |
| --- | --- |
| **Function module**  Event creation by calling function module `SWE\_EVENT\_CREATE oder SAP\_WAPI\_CREATE\_EVENT` | An event can be created from any program by calling the function module `SWE\_EVENT\_CREATE` or `SAP\_WAPI\_CREATE\_EVENT`. Knowledge and experience of ABAP Workbench are required.  The ID of the event, the ID of the triggering object type, and the object type-specific key are passed to this function module as import parameters, and the event container as a table parameter.  For more information, see [Creation of Events by Calling a Function Module](490-creation-of-events-by-calling-a-function-module.md). |
| **ABAP Class**  Event creation by calling the method `RAISE` of the ABAP class `CL_SWF_EVT_EVENT` or by calling the method `RAISE` of an instance of type `IF_SWF_EVT_EVENT`. | An event can be created from any program by calling the method `RAISE` of the ABAP class `CL_SWF_EVT_EVENT` or of an instance of type `CL_SWF_EVT_EVENT`. Knowledge and experience of ABAP Workbench, in particular ABAP objects, are required.  The ID of the event, the object category, the ID of the triggering object type/ABAP class, and the object type-specific key are transferred to this method as import parameters.  For more information, see [Creation of Events by Using ABAP Classes](https://help.sap.com/docs/ABAP_PLATFORM_NEW/a602ff71a47c441bb3000504ec938fea/4f3d19b470421617e10000000a42189b.html?locale=en-US&version=202510.001). |
| **Change Documents**  Event creation when change documents are written | You can set the following system behavior by making entries in the relevant control tables of change document management:  Status changes of objects that are logged as change documents are reported automatically as events as well.  For more information, see [Creation of Events When Change Documents are Written](479-creation-of-events-when-change-documents-are-written.md). |
| **General status management**  Event creation upon status changes | You can set the following system behavior by making entries in the relevant control tables of status management:  The system automatically creates an event for objects that use general status management when an object status changes.  For more information, see [Creation of Events Upon Status Changes](485-creation-of-events-upon-status-changes.md) and in [Tutorial: Event Creation Upon Status Changes](485-creation-of-events-upon-status-changes.md). |
| **Message Control**  Event creation as message type | Events can be created via a connection to message control.  For more information, see [Creation of Events via Message Control](487-creation-of-events-via-message-control.md). |
| **Logistics Information System (LIS)**  Event creation when an exception situation occurs (LIS exception) | The occurrence of an exception situation defined within the LIS as an exception is to cause an event to be created.  For more information, see [Creation of Events Upon LIS Exceptions](488-creation-of-events-upon-lis-exceptions.md). |
| **Business Transaction Events** | For more information, see [Creation of Events via Business Transaction Events](489-creation-of-events-via-business-transaction-events.md). |
| **HR master data**  Event creation when HR master data changes. | To create events when HR master records change, carry out the following IMG activities:   - Activate an event linkage - Define event types for customer-specific business objects - Redefine event types for SAP business objects  These IMG activities can be found in the SAP Reference IMG under   **Personnel Management** → **Global Settings in Personnel Management** → **Business Workflow Events**. |

> **Note**
>
> Not all of the possibilities listed here are available in all SAP systems.

## Activities

You can use a
[wizard](478-wizards-for-event-creation.md) for the creation of certain events.

If you cannot use a wizard, you must adhere to the following procedure when creating customer-specific events:

1. Define the event that you want to create as a component of an object type that you have created in the customer namespace.

   Usually you create this object type as a subtype of an object type supplied by SAP. This extends the functions inherited from the supertype. But you can also create your own object type in the
   **Business Object Repository** without using inheritance from a supertype.

   This procedure is necessary because customer-specific events cannot be defined for object types supplied by SAP. These object types have program character and you cannot change them.

   For more information on creating an object type as a subtype, see
   [Creating Object Types](353-creating-object-types-bor.md).
2. Make this subtype into a
   delegation type of the initial object type.

   For more information, see
   [Adapting Object Types on a Customer-Specific Basis](460-defining-delegation-types-bor.md).
3. Maintain the relevant table settings to create your event.
