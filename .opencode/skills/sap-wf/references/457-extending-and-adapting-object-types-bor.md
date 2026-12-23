# Extending and Adapting Object Types (BOR)
Source: https://help.sap.com/docs/ABAP_PLATFORM_NEW/a602ff71a47c441bb3000504ec938fea/4f345c9b0a7b5542e10000000a421937.html?locale=en-US&version=202510.001

## Use

You can extend an object type to add more object type components not in the standard version. This ensures that productive workflows and tasks remain executable in the same manner with the original object type.

> **Note**
>
> **Example**
> You have to extend an object type if you want to add more events to it, for example.

## Process

You cannot change the object types supplied by SAP. If you want to use one of these object types, but would like to make specific extensions or adaptations in certain areas, you proceed as follows:

1. You create a new object type as a
   subtype of the object type that you want to extend. For more information, see
   [Creating Subtypes](458-creating-a-subtype-bor.md).

   The new object type inherits the components and their implementation from the
   supertype.
2. You modify and add to this object type. You can redefine existing attributes and methods and create new object type components. For more information, see
   [Maintaining an Object Type Component](361-maintenance-of-an-object-type-component-bor.md).
3. You make this object type into a
   delegation type of the supertype. For more information, see
   [Defining Delegation Types](460-defining-delegation-types-bor.md).
