# Interface Display (BOR)
Source: https://help.sap.com/docs/ABAP_PLATFORM_NEW/a602ff71a47c441bb3000504ec938fea/4f35125d46455540e10000000a421937.html?locale=en-US&version=202510.001

## Use

The interface
**Display** contains the method
`Display` for displaying a BOR object.

> **Note**
>
> The interface
> **Display** is always supported if the
> [standard interface](364-standard-interface-bor.md) is supported.

The method
`Display` is implemented for the interface in such a manner that the key field values of the object are displayed as standard. It is also entered as default method in the basic data.

> **Note**
>
> You should redefine the method in the program of the object type with the specific display functionality for the object type concerned so that the object is displayed with the information required.

## Activities

Position the cursor on the entry with a blue background that has the component name
**Interfaces**, and choose
. Enter
`IFDISPL` in the input field.
