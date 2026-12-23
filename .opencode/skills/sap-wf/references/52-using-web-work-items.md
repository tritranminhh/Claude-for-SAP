# Using Web Work Items
Source: https://help.sap.com/docs/ABAP_PLATFORM_NEW/a602ff71a47c441bb3000504ec938fea/4f2c6b340428435ee10000000a421937.html?locale=en-US&version=202510.001

## Use

The workflow system creates a Web work item when a Web activity is executed. If the [Web activity definition](228-call-tab-page.md) specifies that the system should wait for feedback, the Web work item is not set to status **completed** until this reply is received. If the system is not to wait for a reply, the Web work item is not set to status **Completed** until the HTTP reply of the system called is received.

## Features

Web work items are not displayed in the Business Workplace. You can only locate these work items using the [work item selection](609-work-item-selection.md).

A Web work item can also be identified with the type code **R** in the technical information on the workflow.

A Web work item can assume the same statuses as a background work item. For more information, see [Status of a Background Work Item](47-status-of-a-background-work-item.md).
