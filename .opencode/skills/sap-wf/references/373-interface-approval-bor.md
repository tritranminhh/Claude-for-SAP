# Interface Approval (BOR)
Source: https://help.sap.com/docs/ABAP_PLATFORM_NEW/a602ff71a47c441bb3000504ec938fea/4f300daa90645544e10000000a421937.html?locale=en-US&version=202510.001

## Use

You use the interface
**Approval** when you want to offer a method for your BOR object type, which can be used in an
approval task. This interface makes wizard-driven definition of approval workflows easier.

> **Note**
>
> The implementation of this method is always incomplete and not adapted to the current conditions of the object type. You must check and supplement the implementation program.

**Result of this method**

The method
`Approval` has one
result with
**two** possible values. These are specified using the fixed values for the domain
`SWF_APPRES`.

- **0** (
  **object approved**)
- **4** (
  **object rejected**)

In the implementation of this method, the container element
`RESULT` of the method container must be assigned one of the two values at the end.

## Activities

Position the cursor on the entry with a blue background that has the component name
**Interfaces**, and choose
. Enter
`IFAPPROVE` in the input field.
