# Displaying the Work Item Container
Source: https://help.sap.com/docs/ABAP_PLATFORM_NEW/a602ff71a47c441bb3000504ec938fea/4f2507c28bfb18c4e10000000a421937.html?locale=en-US&version=202510.001

## Use

The contents of the container for the relevant work item are displayed in an overall view. You can see the current, runtime-specific data on the specific work item. A distinction should be made between the work item types for which the container is displayed:

- Dialog work item

  The contents of the
  **task container** of the task represented by the work item are displayed.
- Workflow work item

  The contents of the
  **workflow container** of the workflow represented by the work item are displayed.

## Features

In addition to the fields defined and filled by the system, the container also contains any fields created during the definition and filled via a binding. A distinction should be made between:

- **Constants**

  Constants are displayed with their value at the time.
- **Object References**

  Object references are always specified starting with system and client. These are followed by the ID of the object type and the concatenated key of the object.

You can display the attributes of the referenced object using instance
**data details**.
