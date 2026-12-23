# Implement Callback Classes
Source: https://help.sap.com/docs/ABAP_PLATFORM_NEW/a602ff71a47c441bb3000504ec938fea/002b66fbbc0a41b3b38518163a603c98.html?locale=en-US&version=202510.001

The callback classes allow to adapt the behavior of a workflow scenario.

The example allows changing the configuration options that are available within the
**Manage Workflows** application or allows the execution of
custom logic at certain points during the execution of a workflow instance. When a new
scenario is created it will automatically be configured with the default behavior
implementation.

This is represented by the classes `CL_SWF_FLEX_IFS_DEF_APPL_BASE` and
`CL_SWF_FLEX_IFS_RUN_APPL_BASE`. If special handling is not needed,
no change is required.

## Development

Development is only necessary if the default behavior needs to be adapted. In that
case the Definition Data and/or Runtime
Data callback class should be replaced by a class owned by the
scenario developer.

## Adapting the Workflow Modelling

If a Definition Data class is provided, it must be derived
from `CL_SWF_FLEX_IFS_DEF_APPL_BASE`. Redefining methods of the
interface`IF_SWF_FLEX_IFS_DEF_APPL` will allow to adapt the
behavior while modeling a workflow. In general, the implementations must assure that
text properties like SUBJECT and DESCRIPTION are returned in the actual logon
language `SY-LANGU`, as these properties are supposed to be displayed
in the **Manage Workflow** app, while ID is a
language-independent stable identifier for the individual artifact. When redefining
a base class method, it is recommended to always call the base class implementation
via `SUPER` and modify its results, by adding entries or
modify/delete them where applicable.

The supported methods and whether their redefinition are allowed (you can assume
that if it is not stated otherwise on the method the redefinition is allowed ) are
documented in the ABAP workbench documentation of the interface.

## Adapting the Workflow Execution

If a Runtime Data class is provided, it must be derived from
`CL_SWF_FLEX_IFS_RUN_APPL_BASE` and should implement interfaces
`IF_SWF_FLEX_IFS_RUN_APPL` and
`IF_SWF_FLEX_IFS_RUN_APPL_STEP`

> **Note**
>
> Do not use the obsolete `CL_SWF_FLEX_RUN_APPL_BASE` and the
> obsolete interfaces `IF_SWF_FLEX_RUN_APPL` and
> `IF_SWF_FLEX_RUN_APPL_STEP`

Redefining the methods of the interfaces will allow to adapt the behavior during the
workflow execution and allow the execution of custom logic. There are several
runtime callbacks included that allow the developer of a workflow scenario to react
on certain stages of the flexible workflow execution, for example, in the
result\_callback of`IF_SWF_FLEX_IFS_RUN_APPL` the scenario developer
can update the leading object instance according to the result of the flexible
workflow connected to the same.

To ensure a correct error handling and creation of corresponding entries in the workflow log a
redefined method must never throw the `CX_SWF_FLEX_IFS_RUN_NOT_IMPL`,
which is present in the default implementation. This exception will be ignored. It
will suppress any log entry that would be written by the Flexible
Workflow Engine.

For details to the interface methods and parameters refer to the interface
documentation of the ABAP workbench.
