# Extend Process Instance
Source: https://help.sap.com/docs/ABAP_PLATFORM_NEW/a602ff71a47c441bb3000504ec938fea/afe6a7ee3f704e9fb9d065f66a469371.html?locale=en-US&version=202510.001

To extend the process instance there are different BAdIs which can be
implemented.

Implement BAdI `SWF_PROCESS_INST_APP_OBJ_ID` to map a draft ID to an
active instance ID of an application object. This is needed such that workflow knows
which active instance belongs to a specific draft instance of the business object.

Implement BAdI `SWF_PROCESS_INST_SIMULATE` to simulate a workflow start
based on current application object ID. The result is a workflow resource (XML) as a
kind of process preview.

Implement BAdI `SWF_PROCESS_INST_WORKFLOW` to determine workflow instance
ID from active application object ID. Usually, a workflow instance will be started for a
particular application object ID. But it is possible to have more than one workflow per
object instance (example, one in status "completed" and one in status "started"). If the
BAdI is not implemented, the most recent instance for the application object and
scenario is shown. By implementing the BAdI, it is possible to change this behaviour. It
is also possible to return multiple instances. If this is done the UI of the Workflow
Instance component will allow to switch between the returned instances.

For more information see the BAdI documentation and the sample implementation of the
BAdIs.
