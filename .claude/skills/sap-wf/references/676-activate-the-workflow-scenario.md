# Activate the Workflow Scenario
Source: https://help.sap.com/docs/ABAP_PLATFORM_NEW/a602ff71a47c441bb3000504ec938fea/abef0777c0c64dbb8d810c171fb6b57e.html?locale=en-US&version=202510.001

During the import of a scenario, it is registered in the repository of the target system. Before it can be used in the Manage Workflows
editor, it has to be activated in the back-end system.

## Prerequisites

You have the change authorization for maintenance view V\_SWF\_FLEX\_SCACT.

## Context

This activation is client-dependent. The activation can either be delivered by the responsible development team or must be performed
once on the target client.

## Procedure

1. To configure your ABAP system, access the Implementation Guide by choosing **SAP Menu** → **Tools** → **Customizing** → **IMG** → **Execute Project**. Then, choose the **Display SAP Reference IMG** button. Alternatively, enter transaction code
   `SPRO`.

   To display the IMG, see [Displaying the Implementation Guide](https://help.sap.com/docs/ABAP_PLATFORM_NEW/a602ff71a47c441bb3000504ec938fea/521cd184dd2f491a9a4179edb66951c3.html?locale=en-US&version=202510.001).
2. In the Implementation Guide, choose **SAP Customizing Implementation Guide** → **ABAP Platform** → **Application Server** → **Business Management** → **SAP Business Workflow** → **Flexible Workflow** → **Scenario Activation**.
3. Check whether your scenario is displayed in the list and if so, set the **Active** flag. Otherwise, create a new entry
   using the **New Entries** button.

   When changing the **Active** flag on a customizing client, you are prompted for a transport request to which
   the customizing can be assigned. This customizing is imported into all clients of a target system, but previously saved
   settings cannot be updated.

   Tasks and events of activated scenarios are automatically activated by the SAP Business Workflow system job (job name
   SAP\_WORKFLOW\_SYSTEM). It also creates missing event linkages for start events before activation.

   The job log shows the tasks and events that were activated. To check and test the event linkage, use transaction SWETYPV and
   the event trace SWEL.
4. Save your changes.
