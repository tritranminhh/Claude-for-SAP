# Monitor Messages for SAP Build Process Automation Integration
Source: https://help.sap.com/docs/ABAP_PLATFORM_NEW/a602ff71a47c441bb3000504ec938fea/5229cb9f68634fd0bc5445b25cdbda57.html?locale=en-US&version=202510.001

You can monitor the background processes for the integration of the `SAP Build Process Automation`.

## Prerequisites

You have assigned business roles and business users.

## Context

With the **Message Dashboard** or **Message Monitoring Overview**, you can monitor and administrate the
`SAP Build Process Automation` background processing. You can manually trigger or cancel
monitored background tasks that have issues.

AIF messages are deleted after a retention time, which can be configured in AIF customizing. The default value for all
workflow-relevant namespaces and interfaces is set to 7 days.

## Procedure

1. Log on to the SAP Fiori launchpad as an administrator user.
2. With the **Assign Recipients to Users** app, assign the corresponding recipients to a business user.
   1. Select the user for which you want to perform the assignment.
   2. Repeatedly choose **Assign** and successively enter the following recipients:

      | Namespace | Recipient |
      | --- | --- |
      | `/SWFCP`(for workflow capability) | **REC\_PROC\_BGRFC (process bgRFC)**  REC\_RAISE\_EVT (Recipient for raise of event) |
      | `/SWFPV` (for process visibility capability) | **EVENT\_PUBL (Process bgRFC)** |

      Also choose the message types that the user is allowed to view.

      For more information, see [Assigning Users to Recipients](https://help.sap.com/docs/ABAP_PLATFORM_NEW/a602ff71a47c441bb3000504ec938fea/1cefaed5b7a3471cb08564e54d5ba866.html?locale=en-US&version=202510.001).
3. To view the results, open the **Message Dashboard** app.
4. To view the triggered messages, use the **Calendar Monitor** to select the date range and choose
   **Search**.
5. Alternatively, view the results with the **Message Monitoring Overview** app.

   The overview displays the interfaces and message types to which you’re subscribed. To see more details, click a message type.
