# Workflow RFC Monitor
Source: https://help.sap.com/docs/ABAP_PLATFORM_NEW/a602ff71a47c441bb3000504ec938fea/4f2563e48bfb18c4e10000000a421937.html?locale=en-US&version=202510.001

## Use

You can use this function to display the log file of the transactional RFC.

## Features

The log entries are displayed with the target system (log. destination)
`WORKFLOW_LOCAL_<client>`.

Choose this method of access when you want to follow up errors that have occurred in connection with the feedback from work items to the workflow runtime system after their execution. Depending on the general system load, it may take some time until this feedback is delivered.

It is essential that you refer to the information on maintaining the logical destination
`WORKFLOW_LOCAL_<client>` in Customizing.
[Automatic Workflow Customizing](526-automatic-workflow-customizing.md)).

## Activities

The log file is displayed using
**Tools** → **Business Workflow** → **Development** → **Administration** → **Workflow Runtime** → **Workflow RFC Monitor**.
