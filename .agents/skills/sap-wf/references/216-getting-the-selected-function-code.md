# Getting the Selected Function Code
Source: https://help.sap.com/docs/ABAP_PLATFORM_NEW/a602ff71a47c441bb3000504ec938fea/4f32d5ee76c71a5be10000000a42189e.html?locale=en-US&version=202510.001

## Use

You can call functions for processing user actions in the
PAI of your tab page in the usual manner, depending on the function codes assigned on the screen.

The function code triggered on your tab page is only known on the SAP main screen. You must request it in the PAI of your tab page from the SAP main screen.

## Features

The relevant macro is:

`SWL_WIDISP_GET_OKCODE`

The macro could be implemented as follows:

```
`data: okay like sy-ucomm.
[...]
clear okay.
swl_widisp_get_okcode okay.
case okay.
  when ´XXX1´.
    perform [...]
  when ´XXX2´.
    perform [...]
[...]`
```
