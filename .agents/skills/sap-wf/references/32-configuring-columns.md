# Configuring Columns
Source: https://help.sap.com/docs/ABAP_PLATFORM_NEW/a602ff71a47c441bb3000504ec938fea/4ef2a0d57fec2f9be10000000a42189d.html?locale=en-US&version=202510.001

## Prerequisites

The columns that are available are determined in Customizing. For further information see the Implementation Guide (IMG) under **Personnel Management** → **Global Settings in Personnel Management** → **Column Framework** or the IMG for **Organizational Management** under **Hierarchy Framework** → **Column Framework**.

## Context

You can decide which columns should be displayed in different screen areas.

## Procedure



1. Choose.

   The **Column Configuration** dialog box appears.
2. Select the columns that you want to display.

   Some entries represent column groups. If you select one of those entries, the system displays more than one column.
3. Confirm using.

## Results

The columns you selected are displayed.

> **Note**
>
> You can reset all of a user's column configurations using the report RH\_DELETE\_COL\_USER\_SETTINGS. Note that the reset takes place across all applications. For more information, see the report documentation.
