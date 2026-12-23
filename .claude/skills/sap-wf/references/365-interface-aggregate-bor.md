# Interface Aggregate (BOR)
Source: https://help.sap.com/docs/ABAP_PLATFORM_NEW/a602ff71a47c441bb3000504ec938fea/4f382220bd13553fe10000000a421937.html?locale=en-US&version=202510.001

## Use

You can specify the aggregate type of a BOR object type in its basic data if the interface
**Aggregate** is supported. The aggregate type is used to specify functional relationships between object types. There is no inheritance. The attribute
`Aggregate` contains the reference to this aggregate type.

You do not have to implement anything in the program of the object type.

> **Caution**
>
> The input field in the basic data is
> **only available** if the interface
> **Aggregate** is included.

> **Note**
>
> **Example**
> The object type
> `OrderItem` contains the interface
> `Aggregate` and the object type
> `Order` is entered as aggregate type in its basic data.
> This means that the attribute
> `Aggregate` is available in the object type
> `OrderItem` and contains a reference to the object type
> `Order` at runtime.

## Activities

Position the cursor on the entry with a blue background that has the component name
**Interfaces**, and choose
. Enter
`IFAGGREGAT` in the input field.
