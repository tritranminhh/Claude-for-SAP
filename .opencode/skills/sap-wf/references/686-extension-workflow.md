# Extension Workflow
Source: https://help.sap.com/docs/ABAP_PLATFORM_NEW/a602ff71a47c441bb3000504ec938fea/535feaafe3794a439bb5722647acd3ce.html?locale=en-US&version=202510.001

External workflow is a background activity that starts an SAP Workflow Service and waits until the workflow is completed.

To call an external workflow, choose **Extension** in **Create Activity** popup and confirm it.

The SAP Workflow Service Definition ID is entered in the**Manage Workflow** app. To support this feature within a scenario,
the application developer must prepare the scenario with the Extension Workflow step. The developer must define a unique name, short text,
and description only. Then corresponding task is TS77408476. It uses the ABAP class method CL\_SWF\_FLEX\_RUN\_CPWF\_HANDLE=>START\_CP\_WORKFLOW
to start the Extension Workflow. The ABAP class CL\_SWF\_FLEX\_RUN\_CPWF\_CALLBACK is used as callback class to raise the termination event
when the extension workflow gets completed.

The task is read only. It can't be changed by scenario developer.

The scenario developer has to define the outcomes. The outcomes are used to determine the next step in flexible workflow. The result of the
extension workflow will be mapped with the possible outcomes. The extension workflow result is stored in the work item container element
CPWF\_RESULT. This will be compared with the outcome IDs. If no outcome ID fits, the step goes into ERROR.
