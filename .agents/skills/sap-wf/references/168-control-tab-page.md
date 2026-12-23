# Control Tab Page
Source: https://help.sap.com/docs/ABAP_PLATFORM_NEW/a602ff71a47c441bb3000504ec938fea/4f322a23151f5540e10000000a421937.html?locale=en-US&version=202510.001

## Use

On this tab page, you make the fundamental settings for the modeling and execution of this version of the workflow.

## Features

If you set the
**Advance with dialog** indicator, you can set the indicator individually for each step definition. If the indicator is not set, it is removed in every step of the workflow definition and can no longer be set manually.

If you do not make any specifications for the
**maximum node number** or the
**maximum subworkflow level**, the settings made in Customizing by choosing
**SAP Web Application Server** → **Business Management** → **SAP Business Workflow** → **Basic Settings (Workflow System)** → **Maintain Administration Data for Workflow Runtime System** apply.

The system only displays whether this version of the workflow is locked against an instantiation here. You can only change this setting in the classification of the relevant multistep task.

By using
**Performance Optimization** you specify what data is to be logged by the system. The more data you have logged, the more the system performance suffers.

> **Note**
>
> If you choose
> **Only log errors**, the workflow log does not contain any attachments, objects, forwarding information, or information in the area
> **Details**.

Using the
**Lock properties** of the workflow system, you define at what stage during the execution of a workflow a lock is set. In
**Locking properties for sequential workflows**, a lock is set at the start of a work item that lasts as long as a synchronous chain. In the
**Standard procedure**, a lock is set every time a work item is executed. The first alternative has better performance, but SAP recommends that you only use this if the workflow does not contain any parallel sections, because it can lead to lock conflicts.

In the
**Persistence profile**, you specify whether the containers for the workflow are saved in normal tables or in an XML table. For compatibility reasons, structure persistence is activated for workflows from earlier releases (compatibility mode). For new workflows, XML persistence is used as standard.

> **Note**
>
> SAP recommends that you use XML persistence for existing workflows as well, because this will improve performance when executing workflows. You only need structure persistence if you have developed your own programs that use normal tables.
