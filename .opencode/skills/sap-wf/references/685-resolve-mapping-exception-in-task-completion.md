# Resolve Mapping Exception in Task Completion
Source: https://help.sap.com/docs/ABAP_PLATFORM_NEW/a602ff71a47c441bb3000504ec938fea/7fd02e26683a406190667e5f0b101c05.html?locale=en-US&version=202510.001

If a mapping exception occurs, you need to adapt the exporting fields of the task container and retrigger the completion
event.

## Context

If a mapping exception occurs during the execution of the completion event in the task instance, then the task log for the **Executed
Action** SWW\_RUN\_CPWF\_JSON\_TO\_CNT contains a message, for example, `Error: Data loss`.

## Procedure

1. Adapt the exporting fields of the task container. Set them to the expected type of the incoming context of `workflow capability within the SAP Workflow Management service`.
2. Retrigger the event using either SAP GUI (on premise only) or the AIF Monitoring apps in the SAP Fiori launchpad.
   1. Start transaction SWEQADM.
   2. Goto the **Linkages with Errors** tab.
   3. Select the line with **Object Type CL\_SWF\_RUN\_CPWF\_HANDLE** and **Event
      WORKFLOW\_COMPLETED**.
   4. Choose the **Deliver Again** button.
   5. In the dialog window, select the event and choose **Continue**.
   1. In the SAP Fiori launchpad, open the AIF Monitoring application, for example, **Message Dashboard** or
      **Message Monitoring Overview**.

      These apps correspond to the transactions AIF/ERR and AIF/IFMON in the backend system.
   2. In the **Assign Recipients** app, assign your user to namespace SWFEQ, interface QUEUE\_ITEM.

      See [Monitor Messages for SAP Business Workflow](https://help.sap.com/docs/ABAP_PLATFORM_NEW/a602ff71a47c441bb3000504ec938fea/b5670aaaa2364a29935f40b16499972d.html?locale=en-US&version=202510.001) make sure t select the right version of the
      document.
   3. In the monitoring application, search for the failing event, and then either restart or cancel it.
