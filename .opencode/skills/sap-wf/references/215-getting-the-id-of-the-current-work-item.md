# Getting the ID of the Current Work Item
Source: https://help.sap.com/docs/ABAP_PLATFORM_NEW/a602ff71a47c441bb3000504ec938fea/4f335e4134b72e4fe10000000a42189e.html?locale=en-US&version=202510.001

## Use

In order to read work item data or execute functions on the work item on your tab page, you need the ID of the work item currently displayed.

This ID must be requested from the SAP main screen.

## Features

The relevant macro is:

`SWL_WIDISP_GET_WI_ID`

The macro could be implemented as follows:

```
            `[...]
clear g_wi_id.
swl_widisp_get_wi_id g_wi_id.
[...]`
```
