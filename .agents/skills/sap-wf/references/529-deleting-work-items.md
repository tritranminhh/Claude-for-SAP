# Deleting Work Items
Source: https://help.sap.com/docs/ABAP_PLATFORM_NEW/a602ff71a47c441bb3000504ec938fea/4f244122b4a118c5e10000000a421937.html?locale=en-US&version=202510.001

## Use

This report deletes work items from tables **without archiving**.

> **Caution**
>
> Therefore, this report should **not** be used in a **production system**.

In a **production system** you **must** use [archive management](https://help.sap.com/docs/ABAP_PLATFORM_NEW/a602ff71a47c441bb3000504ec938fea/8d3e704c462a11d189000000e8323d3a.html?locale=en-US&version=202510.001) to archive and delete work items in order to ensure data consistency.

## Features

On the selection screen, you can set the following indicators in **Technical Settings**.

- **Number of work items per LUW**

  Here you can enter the number of work items to be deleted per database transaction. The setting is database-specific. For more information, see **SAP Note** [107410](https://me.sap.com/notes/107410).
- **Delete immediately**

  If you set this indicator, the work items selected are deleted immediately.

  Otherwise, a list is displayed in which you can delete work items using the function. You can also go to the workflow log by double-clicking.
- **Delete log data as well**

  If you set this indicator, the log data for the selected work items is deleted from the workflow log.

## Activities

You can access this function by choosing **Tools** → **Business Workflow** → **Development** → **Administration** → **Workflow Runtime** → **Reorganization** → **Delete Work Item.**
