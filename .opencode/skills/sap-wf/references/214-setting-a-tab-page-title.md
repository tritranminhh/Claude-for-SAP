# Setting a Tab Page Title
Source: https://help.sap.com/docs/ABAP_PLATFORM_NEW/a602ff71a47c441bb3000504ec938fea/4f351961148813cfe10000000a42189d.html?locale=en-US&version=202510.001

## Use

You use this macro to define the title of a user-defined tab page.

## Features

The macro used for this purpose is:

`SWL_WIDISP_SET_TITLE`

The macro could be implemented as follows:

```
`FORM INIT_D0100.
[...]
*- Initialisierungen
        SWL_WIDISP_SET_TITLE 'Mein Titel'.
[...]`
```
