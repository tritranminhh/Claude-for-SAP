# Getting a "Dirty Flag"
Source: https://help.sap.com/docs/ABAP_PLATFORM_NEW/a602ff71a47c441bb3000504ec938fea/4f3383c933bb2b93e10000000a42189e.html?locale=en-US&version=202510.001

## Use

If you present data on your tab page, which can change during the life cycle of a work item, you must update it in the
PBO of your tab page.

You can find out whether the data must be updated from the SAP main screen.

## Features

The relevant macro is:

`SWL_WIDISP_GET_DIRTY`

The macro could be implemented as follows:

```
`[...]
data: my_flag like sy-input.
swl_widisp_get_dirty my_flag.
if my_flag = ´X´.
  perform read_data_and_refesh_screen.
endif.
[...]`
```
