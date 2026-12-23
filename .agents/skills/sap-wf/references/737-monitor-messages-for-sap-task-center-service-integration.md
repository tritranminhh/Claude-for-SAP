# Monitor Messages for SAP Task Center Service Integration
Source: https://help.sap.com/docs/ABAP_PLATFORM_NEW/a602ff71a47c441bb3000504ec938fea/1f7e896f0ac04284a60c40c89e2dee20.html?locale=en-US&version=202510.001

You can monitor the background processing for the SAP Task Center service integration.

## Prerequisites

- You have assigned business roles and business users.
- You have activated the communication scenario SAP\_COM\_0542 that covers the specific integration of SAP Business Workflow (including flexible
  workflow) with SAP Workflow Management.

## Context

With the **Message Dashboard** or **Message Monitoring Overview**, you can monitor and
administrate the SAP Business Workflow background processing. You can manually trigger or cancel monitored background tasks that have
issues.

AIF messages are deleted after a retention time, which can be configured in AIF customizing. The default value for all
workflow-relevant namespaces and interfaces is set to 7 days.

## Procedure

1. Log on to the SAP Fiori launchpad as an administrator user.
2. With the **Assign Recipients to Users** app, assign the corresponding interface to a business user.
   1. In the **Namespace** field, enter the namespace for SAP Task Center service integration:
      `/SWFTP`.
   2. Select the interfaces using the recipient name: PUSH\_BGRFC (Process bgRFC).

   For more information, see [Assigning Users to Recipients](https://help.sap.com/docs/ABAP_PLATFORM_NEW/a602ff71a47c441bb3000504ec938fea/1cefaed5b7a3471cb08564e54d5ba866.html?locale=en-US&version=202510.001).
3. To view the results, open the **Message Dashboard** app.
4. To view the triggered messages, use the **Calendar Monitor** to select the date range and choose
   **Search**.
5. Alternatively, view the results with the **Message Monitoring Overview** app.

   The overview displays the interfaces and message types to which you’re subscribed. To see more details, click a message type.
