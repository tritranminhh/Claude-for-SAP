# Interface Extended Approval (BOR)
Source: https://help.sap.com/docs/ABAP_PLATFORM_NEW/a602ff71a47c441bb3000504ec938fea/4f300b8990645544e10000000a421937.html?locale=en-US&version=202510.001

## Use

You include the interface
**Extended approval** when you want to offer a method for an BOR object type, which can be used in an
extended approval task.

> **Note**
>
> The implementation of this method is always incomplete and not adapted to the current conditions of the object type. You must check and supplement the implementation program.

**Result of this method**

The method
`XApproval` has one
result with
**four** possible values. The values are specified using the fixed values for the domain
`SWF_XAPPRE`:

- **0** (object approved)
- **1** (object proposed for approval)
- **3** (object proposed for rejection)
- **4** (object rejected)

In the implementation of this method, the container element
`RESULT` of the method container must be assigned one of the four values at the end.

## Activities

Position the cursor on the entry with a blue background that has the component name
**Interfaces**, and choose
. Enter
`IFAPPROVEX` in the input field.
