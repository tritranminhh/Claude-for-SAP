# Work Item Display Tab Page
Source: https://help.sap.com/docs/ABAP_PLATFORM_NEW/a602ff71a47c441bb3000504ec938fea/5b60a0ca64ef430487cc1c767fc75daf.html?locale=en-US&version=202510.001

## Use

On the tab page
**Work item display**, you can customize the work item display with an additional tab page, and the work item preview with graphics or text.

> **Note**
>
> This tab page is not available for activities with background processing.

## Features

**Work item text**

The work item that represents this step is displayed with the work item text in the workflow inbox, in the work item selection hit list and in the workflow log. The work item text can only be changed in the task definition.

**Step-specific tab page for work item display**

An additional tab page is added to the work item display. This tab page is displayed in addition to the three tab pages
**Basic data**,
**Activities**, and
**Available objects** as the first tab page of the work item display. This additional tab page only appears when work items that represent this step are displayed. This tab page can be used, for example, to:

- Display important information from the current process, which does not appear in the work item display as standard.
- Provide functions that the end user has to execute often.
- Create a customer-specific 'look and feel'.

**Adapting the work item preview in the Business Workplace**

A user exit is available to customize the work item preview. For more information, see
[User Exit for Work Item Preview](221-user-exit-for-work-item-preview.md).

> **Note**
>
> The user decision can be executed in the work item preview. Choose
> **Executable in the work item preview** to enter the function module needed.

> **Caution**
>
> If secondary methods are to be executed or methods before or after the work item execution in a user decision, the field
> **Function module** must not contain an entry.

## Activities

**Step-specific tab page for work item display**

Enter the program and the number of the screen into the relevant input fields. For more information, see
[Programming a Step-Specific Tab Page](212-programming-a-step-specific-tab-page.md).

**Adapting the work item preview in the Business Workplace**

Enter the function module that you want to use in the input field
**Function module**. You can create a function module using a template by selecting
.
