# Definition of Events for Object Types (BOR)
Source: https://help.sap.com/docs/ABAP_PLATFORM_NEW/a602ff71a47c441bb3000504ec938fea/4f3453f70a7b5542e10000000a421937.html?locale=en-US&version=202510.001

## Use

You define events for a BOR object type, if a status change in an object of this type is to be published across the system. Potential event receivers can then react to this event.

You use an event in a workflow under the following circumstances:

- In a task definition or in the version-independent basic data of a workflow as a triggering event

  The workflow or task is started when the event is triggered.
- In a task definition as a terminating event

  The task is terminated when the event is triggered.
- In the version-dependent basic data for a workflow

  For more information, see [Version-Dependent Basic Data of a Workflow](167-version-dependent-basic-data-of-a-workflow.md).
- In a workflow definition for steps of the types **Event creator** and **Wait for event**.

  The event is triggered (event creator) or the workflow is continued when the event is triggered (wait for event).

  > **Note**
  >
  > The event is not normally triggered in the implementation program, but instead by an event creation. You can use the function modules `SWE_EVENT_CREATE` or `SAP_WAPI_CREATE_EVENT` to trigger an event.

## Integration

Events are published without the creating application knowing whether a receiver reacts to them. The workflow system creates type linkages or instance linkages for potential receivers in the SAP Business Workflow environment. These are evaluated by the event manager. For more information, see [Using Events](476-using-events.md).

Every event has an event container that contains data about the context of its creation. The data is passed to the task or workflow using a binding. For more information, see [Binding Definitions from Event Container](339-binding-definitions-from-event-container.md).

## Prerequisites

Before creating a new event, check whether the event is already defined in an interface. If so, include this interface in the definition of your object type.

## Activities

To create an event, position the cursor on the name **Events** (blue background), and select.

Assign an event instance, a name and a short description. Keep in mind the [rules for naming object type components](355-rules-for-naming-object-type-components-bor.md).

> **Note**
>
> The workflow system does not differentiate between uppercase and lowercase for event instance IDs.

Set the indicator **Triggering object does not exist** if the object has been deleted.

The [workflow system elements are in the event container](https://help.sap.com/docs/ABAP_PLATFORM_NEW/a602ff71a47c441bb3000504ec938fea/4f3def9670421617e10000000a42189b.html?locale=en-US&version=202510.001) as standard. If the event container is to contain other container elements, you must define parameters for this event. For more information, see [Definition of Event Parameters](393-definition-of-event-parameters-bor.md).
