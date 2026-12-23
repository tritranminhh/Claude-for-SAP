# Implementation of Interfaces (BOR)
Source: https://help.sap.com/docs/ABAP_PLATFORM_NEW/a602ff71a47c441bb3000504ec938fea/4f381f38bd13553fe10000000a421937.html?locale=en-US&version=202510.001

## Use

You use this function to define the
interfaces that your BOR object type supports. SAP supplies interfaces that you can use when defining your own object types.

Using interfaces standardizes the definition of the object type components.

## Integration

Using an interface guarantees that the object type fully supports the methods (with all parameters and all exceptions), attributes and events in the interface.

If your object type is to support an
abstract interface, you
**must** redefine and implement the inherited attributes and methods.

> **Note**
>
> When redefining methods, you can only change the implementation of the method in the implementation program. The interface (parameters and exceptions) can only be extended.

## Features

All objects types support the
[standard interface](364-standard-interface-bor.md). This contains the interfaces
[Check existence](364-standard-interface-bor.md) and
[Display](364-standard-interface-bor.md). The functionally related attributes, methods, and events already defined in the interfaces are hence available to the object type.

## Activities

You can add other interfaces to your object type. Position the cursor on the entry on a blue background with the component name
**Interfaces** and select
. This displays a selection list in which you can choose the interfaces your object type is to support.
