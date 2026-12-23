# Definition of Event Container
Source: https://help.sap.com/docs/ABAP_PLATFORM_NEW/a602ff71a47c441bb3000504ec938fea/4f3a0de160a818c9e10000000a42189e.html?locale=en-US&version=202510.001

## Use

The event container contains the
event parameters as container elements. If you define
triggering events or
terminating events for a task, you can specify the binding from the event container to the task container. If you define triggering events for a workflow, you can specify the binding from the event container to the workflow container.

You define a binding from the workflow container to the
[event container](294-event-creator.md) in the definition of an event creator.

You define a binding from the event container to the workflow container in the definition of a
[wait step](297-wait-step.md).

## Features

The event container contains
[workflow system elements](https://help.sap.com/docs/ABAP_PLATFORM_NEW/a602ff71a47c441bb3000504ec938fea/4f3def9670421617e10000000a42189b.html?locale=en-US&version=202510.001) as standard. You can add more container elements to the event container within object type definition in the
**Business Object Builder**. This is not usually necessary, however.

The event container can contain additional elements if the event was triggered by an inbound XML message. The data of this XML message is then sent to the event container.
