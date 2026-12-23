# Organizational Assignment of a User
Source: https://help.sap.com/docs/ABAP_PLATFORM_NEW/a602ff71a47c441bb3000504ec938fea/4f2c67b40428435ee10000000a421937.html?locale=en-US&version=202510.001

## Use

The worklist displayed is formatted specifically for the user who is logged on. You can query this user's organizational assignment.

## Prerequisites

The functions described depend on a setting in a [system table of the organizational management](617-workflow-relevant-data-for-organizational-management.md).

## Features

The organizational assignment of a user is buffered and read at each new logon or once a day (but not each time the Business Workplace is called).

If the organizational assignment of a user changes while the user is logged on and must be updated, you choose **Settings** → **Workflow Settings** → **Refresh Organizational Environment** in the Business Workplace.

## Activities

To view current information on the assignment of the user logged on in the organizational plan of the enterprise, choose **Settings** → **Workflow Settings** → **Display Organizational Assignment** in the Business Workplace.

> **Note**
>
> The following information is displayed for the user logged on:
> - The name maintained in the user address
> - The organizational unit
> - The position the user occupies
> - The job describing the position
> By double-clicking on an entry, you can **display the staff assignments** or the **job description**.
