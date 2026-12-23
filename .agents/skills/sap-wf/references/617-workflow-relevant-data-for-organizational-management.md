# Workflow-Relevant Data for Organizational Management
Source: https://help.sap.com/docs/ABAP_PLATFORM_NEW/a602ff71a47c441bb3000504ec938fea/4f277b83f0e95687e10000000a42189b.html?locale=en-US&version=202510.001

## Use

You
`can` maintain workflow-relevant data for Organizational Management using table
`T77S0`.

## Features

**Change active plan version**

Table
`T77S0` contains the value of the active plan version. This value is set in Customizing. In
**SAP Business Workflow** automatic workflow Customizing, the value
`01` is entered for the active plan version if the field was previously blank.

This setting can be processed using transaction
`OOAP`.

**Work item display for substitutes**

Table
`T77S0` contains an indicator specifying whether the substitute should automatically see the additional work items when a substitution is activated. This indicator should be set.

This setting can be processed using transaction
`SM30`. The indicator must bet set for
`AUTOF`.

**Default value for task classification**

Table
`T77S0` contains an entry for the default value for task classification. The default value is
`NO_CLASS`.

This setting can be processed using transaction
`SM30`. The entry must be made for
`DEFCL`.

**Buffering in the Organizational Management environment**

Table
`T77S0` contains information about the buffering of tasks. You can refresh the buffer manually with the report
`RHWFINDEXRESET`. The buffer is refreshed
**automatically** once a day.

> **Caution**
>
> The buffer must be refreshed manually for changes to a workflow definition to take effect immediately. Refreshing does, however, have a negative influence on performance.

You can refresh the runtime buffer manually by choosing
**Tools** → **Business Workflow** → **Development** → **Administration** → **Workflow Runtime** → **Synchronize Runtime Buffer**.

## Activities

You can access automatic Workflow Customizing by choosing
**Tools** → **Business Workflow** → **Development** → **Utilities** → **Automatic Workflow Customizing**. For more information, see
[Automatic Workflow Customizing](526-automatic-workflow-customizing.md).
