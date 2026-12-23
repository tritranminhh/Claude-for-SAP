# Maintenance of Reference to Object Method
Source: https://help.sap.com/docs/ABAP_PLATFORM_NEW/a602ff71a47c441bb3000504ec938fea/4f30b542847b18c7e10000000a42189e.html?locale=en-US&version=202510.001

## Use

You define the activity that is executed with a task by specifying the required object type category, object type, and required method on the
**Basic data** tab page.

**Object Type Categories**

You can use object types from the following object type categories:

- **BOR object type**

  The required object type and relevant methods must be defined and activated in the Business Object Builder.
- **ABAP class**

  ABAP classes that implement the interface
  `IF_WORKFLOW` can be used in workflows (see also:
  [Interface IF\_WORKFLOW](https://help.sap.com/docs/ABAP_PLATFORM_NEW/a602ff71a47c441bb3000504ec938fea/4fd8f6e6a4211217e10000000a42189d.html?locale=en-US&version=202510.001)).

**BOR object type**

The system takes the following from the definition of the object method, as applicable:

- **Synchronous object method**
- **Object method with dialog**

You cannot change these.

If method parameters are defined for the object method, the system gives you the option of creating relevant container elements automatically in the task container. The names of these container elements are then identical in the task container and the method container. You should make use of this option.

For more information, see
[Binding Definition from Method Container](340-binding-definition-from-method-container.md) and
[Binding Definitions from Task Container](340-binding-definition-from-method-container.md).

Navigation

By double-clicking on the object type ID or method ID entered, you can go to the relevant object type in the
[Business Object Builder](351-business-object-builder.md) and process it.

> **Caution**
>
> For technical reasons, the workflow system can only process method parameters when using the persistence profiles
> **structure persistence** or
> **compatibility mode** that were created with a
> data type reference to a structure or a table under the following circumstances:
> - The total length of all fields of the table or the structure does not exceed 255 characters.
> - Only alphanumeric data types are used in the fields of the table or structure.

**ABAP Classes**

For more information about using ABAP classes in workflows, see
[ABAP Classes in Workflow](https://help.sap.com/docs/ABAP_PLATFORM_NEW/a602ff71a47c441bb3000504ec938fea/4f3d107270421617e10000000a42189b.html?locale=en-US&version=202510.001) and
[ABAP Classes in Process Steps](https://help.sap.com/docs/ABAP_PLATFORM_NEW/a602ff71a47c441bb3000504ec938fea/4f3d107270421617e10000000a42189b.html?locale=en-US&version=202510.001).
