# Control Tab Page
Source: https://help.sap.com/docs/ABAP_PLATFORM_NEW/a602ff71a47c441bb3000504ec938fea/4f3120ec925e553fe10000000a421937.html?locale=en-US&version=202510.001

## Use

The technical specifications for sending a mail are located on this tab page. You do not have to make any changes on this tab page as a rule.

## Activities

The following specifications apply:

**Task**

The system enters a newly created mail task in this field automatically. This is always a synchronous background task to which no possible agents have to be assigned.

**Binding**

This binding for this task is generated automatically. You do not usually have to process this yourself.

**Step name**

The subject of the mail is used as the step name as standard. You can change the name here.

**Outcome name**

This step always has an outcome. The name of this outcome is
**Mail sent** as standard. You can change the name here.

**Not in workflow log**

Set this indicator if work items for this step are to appear neither in the
[standard](68-workflow-log-standard-view.md) workflow log nor in the
[graphical workflow log](68-workflow-log-standard-view.md).
