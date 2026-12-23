# API Reference
Source: https://help.sap.com/docs/ABAP_PLATFORM_NEW/a602ff71a47c441bb3000504ec938fea/7cfa5505ad9f43e08e1622e64b63bd81.html?locale=en-US&version=202510.001

The subsequent APIs have been adapted so that they support key versions.

In particular, if the object types that are now defined with a technical object key are used,
you will need to adapt the application coding so that it works with logical
keys.

The following sections cover three main aspects:

- [Macros for Object Programs](439-macros-for-object-programs.md "These macros are used in the implementation of business object types."): Marcos that are used for
  the implementation of business object types
- [Macros for Creating Object Instances](442-macros-for-creating-object-instances.md "The BOR API provides several macros for creating the business object instances. These instances are required for invoking methods."): Macros that are used for working with
  business objects
- [Function Modules (RFC-Enabled)](447-function-modules-rfc-enabled.md "You can use the BOR API function modules instead of the macros."): Function modules that are invoked by
  the macros mentioned above

SAP Note [2822074](https://me.sap.com/notes/2822074)  introduces new authorization checks for
creating business object instances using RFC. These are described in more detail in
SAP Note [2845081](https://me.sap.com/notes/2845081).
