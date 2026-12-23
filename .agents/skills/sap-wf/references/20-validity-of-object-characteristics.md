# Validity of Object Characteristics
Source: https://help.sap.com/docs/ABAP_PLATFORM_NEW/a602ff71a47c441bb3000504ec938fea/4ef2ba8d7fec2f9ae10000000a42189d.html?locale=en-US&version=202510.001

## Use

You store the characteristics of an object on tab pages in the detail area. The characteristics of an object can change with time. For this reason, an exact representation of your organizational plan is available according to a specific time period. You determine the validity of object characteristics, according to your requirements, when you create them.

## Features

**Key Date and Periods**

In the
**Organization and Staffing** and the
**Organization and Staffing (Workflow)** views

- period mode is always set, which displays all existing periods key date mode is set,
- this displays the key date and the current period

**System Response**

Each time data is changed using a tab page in the
**detail area**, a new period is created for this tab page. It is valid from the date in the
**Valid from** field and until the date in the
**Valid to** field. The previous period is automatically terminated on the day before the new period.

A new period is also created, if you make a change outside the detail area, which affects the tab pages, for example, if you create a new position in the overview area.

In key date mode, if more than one period exists for a tab page, this is indicated by a
. This indicated that assignments which you are making are valid alongside the current period. If there is only one period, this is indicated by a
. In this case, the duration of the new assignment includes the duration of the current period.

## Activities

Scroll through the existing periods for object characteristics using
and
or
and
. Alternatively, you can use
to select a period directly.

When you are changing data, enter the date from when the data is to be valid in the
**Valid to** field, and the date until it is to be valid in the
**Valid to** field.

By selecting
switch to key date mode, to assign objects in the detail area.
