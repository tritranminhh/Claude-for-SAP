# Maintaining the Assignment Between Event with Field Restrictions and Change Document
Source: https://help.sap.com/docs/ABAP_PLATFORM_NEW/a602ff71a47c441bb3000504ec938fea/4f3e4a1142101a50e10000000a42189b.html?locale=en-US&version=202510.001

## Prerequisites

To restrict the event creation with regard to whether the change refers to specific fields or fulfills specific conditions, proceed initially as described under
[Maintaining the Assignment Between Change Document and Event Without Field Restrictions](480-maintaining-assignment-between-event-without-field-restricti.md).

## Procedure



1. Select a change document-event assignment and call the dependent view
   **Complex Field Restrictions**.

   This displays the screen for changing a condition. You process the condition in the upper half of the screen. An existing condition may already be displayed there.
2. Determine the condition that is to trigger the event.

   See the documentation on the
   [condition editor](180-condition-editor.md).
3. Exit the condition editor and select
   **Save**.

   > **Note**
   >
   > Via the dependent view
   > **Field Restrictions**, you can determine a more simple field restriction (comparison of an "old" value with a "new" value). From there you can also go to the condition editor via
   > **expert mode**.
