# Periodic Data Transfer
Source: https://help.sap.com/docs/ABAP_PLATFORM_NEW/a602ff71a47c441bb3000504ec938fea/4f30ece8846c18cae10000000a42189e.html?locale=en-US&version=202510.001

## Use

The data for the WIS has to be read from the runtime tables of the workflow system, formatted and then copied to the information structures of the LIS. The data is not transferred in a continuous automatic process, instead it is copied by the "data retrieval program"
**RMCADATA**. You must schedule this program periodically.

> **Caution**
>
> In order to be able to use the WIS productively, you have to carry out the activities described below.

## Prerequisites

Only those work items are copied to the WIS that have the status
**completed**.

Another restriction is that work items that are
**parts of a workflow** are only copied when the workflow has the status
**completed**.

## Features

The "data retrieval program"
**RMCADATA** reads selected data on the work items that fulfill the above requirements from the runtime tables, and then transfers this data to the LIS in the communication structure
**MCWF\_TRANS**. The LIS then "distributes" it to the information structures. The data refers to completed work items of the following types:

- Work item of type W (dialog work item) representing a single-step task with dialog
- Work item of type B (background work item) representing a single-step task without dialog
- Work item of type F (workflow) representing a multistep task.

Only part of the data transfer to the LIS is distributed to the individual information structures. The way in which the data is distributed is controlled by
**update rules**. These rules have to be set for each information structure.

> **Note**
>
> You can extend the communication structure
> **MCWF\_TRANS** on a customer-specific basis. You have to program a user exit for extended data retrieval. This procedure is described below.

## Activities

**Creating a variant for the report RMCADATA**

Create a variant for the report
**RMCADATA** that assigns the selection criterion
**evaluation period** a variably calculated date.

**Schedule Job**

Define a job that has the report
**RMCADATA** as its only step, and schedule it periodically.
