# Wait Step
Source: https://help.sap.com/docs/ABAP_PLATFORM_NEW/a602ff71a47c441bb3000504ec938fea/4f341402d46f17a6e10000000a42189d.html?locale=en-US&version=202510.001

## Use

A wait step (
) can wait for:

- An event
- A condition
- A local event
- An event that is initially received by the workflow.

At runtime, a wait step is represented by a
wait step work item. Wait step work items are not displayed in the Business Workplace. You can, however, locate these using
[work item selection](609-work-item-selection.md).

**Correlations**

You can use a
[correlation](https://help.sap.com/docs/ABAP_PLATFORM_NEW/a602ff71a47c441bb3000504ec938fea/4f3a127860a818c9e10000000a42189e.html?locale=en-US&version=202510.001) when
**waiting for an event** and when
**waiting for an event** by using workflow. A correlation enables you to identify objects that belong together, for example an invoice and the corresponding order.

## Features

**Wait for event**

When waiting for an event, the wait step is terminated when the event specifies occurs. This event terminates
**all** wait steps waiting for this event.

You can use this type of wait step for the following purposes:

- To suspend the workflow until a defined
  event has occurred.

  > **Note**
  >
  > **Example**
  > A workflow is to wait until documents requested have been provided for an applicant activity. Once the requested documents are received, the transaction used for inbound processing and archiving creates an event which the wait step waits as a receiver.
- To wait for an event in a parallel processing branch, which renders processing in the other branches unnecessary.

  > **Note**
  >
  > The event for which the wait step waits should
  > **not** be created in the other branches of the fork.
- Wait for the result or a message from another workflow that was started in another system by the WebFlow function.
- Wait for a message of the process that the workflow started using a Wf-XML message.

**Wait for Condition**

When waiting for an event, the wait step is terminated when the corresponding condition returns the value
**true**.

**Wait for Local Event**

When waiting for a local event, the wait step is terminated when this event occurs.

**Wait for Event Via Workflow**

When waiting for an event via the workflow, the event is initially received and temporarily saved by the workflow. Once the wait step has been activated, the event is forwarded to the wait step. When waiting using Workflow, an event can complete a maximum of
**one** wait step. If more than one wait step is active, the event completes the oldest wait step.
