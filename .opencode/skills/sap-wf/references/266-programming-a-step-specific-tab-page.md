# Programming a Step-Specific Tab Page
Source: https://help.sap.com/docs/ABAP_PLATFORM_NEW/a602ff71a47c441bb3000504ec938fea/178ad51eabdb48b1b630d15ab4ba61d6.html?locale=en-US&version=202510.001

## Use

To define your own tab page, you create a module pool with a screen as a subscreen in the customer namespace.

> **Note**
>
> Screen `SWL0` is provided in program `SAPLSWL0` in function group `0100`. This example shows the most important data for the leave request object and demonstrates the three functions **Resubmit approval**, **Create attachment**, and **Display request**. Use this example for an activity that refers to the method `APPROVE` of the object type `FORMABSENC`.

The main screen (and the other tab pages) of the work item display are contained in an ABAP module pool. Communication between the main screen and your customer-defined tab page has purposely been kept simple and is easy to implement using a set of macros. Insert the include `<widisp>` in the top include of your module pool in order to use these macros:

```
`include <widisp>.`
```

|  |  |
| --- | --- |
| **Macro** | **For more information, see** |
| `SWL_WIDISP_GET_INIT` | [Getting the Initial Screen Run](213-getting-the-initial-screen-run.md) |
| `SWL_WIDISP_SET_TITLE` | [Setting a Tab Page Title](214-setting-a-tab-page-title.md) |
| `SWL_WIDISP_GET_WI_ID` | [Getting the ID of the Current Work Item](215-getting-the-id-of-the-current-work-item.md) |
| `SWL_WIDISP_GET_OKCODE` | [Getting the Selected Function Code](216-getting-the-selected-function-code.md) |
| `SWL_USER_WIDISP_SET_OKCODE` | [Setting a Function Code](217-setting-a-function-code.md) |
| `SWL_WIDISP_CLEAR_OKCODE` | [Deleting a Function Code](218-deleting-a-function-code.md) |
| `SWL_WIDISP_SET_DIRTY` | [Setting a “Dirty Flag”](219-setting-a-dirty-flag.md) |
| `SWL_WIDISP_GET_DIRTY` | [Getting a “Dirty Flag”](220-getting-a-dirty-flag.md) |

You usually want to offer data or functions on your tab page, which refer to the objects that are also referenced in the container of the work item. You can use the function module `SAP_WAPI_GET_OBJECTS` from the SAP WAPI interface to establish the objects associated with the work item.

> **Note**
>
> All released function modules of the SAP WAPI interface are in the development class SWR.
