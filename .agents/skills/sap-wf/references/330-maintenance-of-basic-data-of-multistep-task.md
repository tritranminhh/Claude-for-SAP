# Maintenance of Basic Data of Multistep Task
Source: https://help.sap.com/docs/ABAP_PLATFORM_NEW/a602ff71a47c441bb3000504ec938fea/4f3dfa6270421617e10000000a42189b.html?locale=en-US&version=202510.001

## Use

The basic data is used to identify a multistep task.

## Features

The tab page
**Basic Data** is used for processing the
[names of the multistep task](193-editing-names.md).

**Identification of a multistep task**

Each multistep task is identified with an 8-digit number and the organizational object type
**WS** (for workflow template) or
**WF** (for workflow task). The number is assigned automatically by the system when a newly created multistep task is saved.

You define the first three digits of the number (prefix number) in Customizing.

**Transport**

As cross-client transport objects (transport object
`PDWS`),
**workflow templates** are always connected to the transport system.

**Workflow tasks** are only connected to the transport system in a particular client if
**Automatic recording of changes** is set for this client in table
`T000`. In other clients, you can include workflow tasks in a transport request manually. To do this, choose
**Workflow Task** → **Transport**.

## Activities

If you do not save the multistep task as a local object, you must specify a package when saving. The system completes the fields
**Package** and
**Application Component** from this.
