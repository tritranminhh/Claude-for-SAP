# Activating Your Task Provider for Push Notifications
Source: https://help.sap.com/docs/ABAP_PLATFORM_NEW/a602ff71a47c441bb3000504ec938fea/0a0b98f4d8594f17809ab9c3ae97a993.html?locale=en-US&version=202510.001

Activate your task provider to enable push notifications in the SAP Fiori style for your
workflows in SAP Business Workflow.

## Context

You have to activate your task provider once, so that the **Provider**
button in transaction `SWF_PUSH_NOTIF1` turns green. Only then
can you configure your application to enable push notifications.

## Procedure

1. Call transaction `SPRO` and start the **SAP Reference
   IMG**.
2. Search for **Notification**.
3. Select the entry **Notification Channel Provider Enablement**.
4. Choose **Administration** → **Notification Provider Settings** → **Register Notification Providers**.
5. For **Notification Provider ID**, enter
   SAP\_BUSINESS\_WORKFLOW.
6. For **Provider Class**, enter
   CL\_SWF\_PUSH\_NOTIF\_PROVIDER.
7. For **Description**, enter a description.
8. Choose **Administration** → **Notification Provider Settings** → **Manage Notification Providers**.
9. Choose **New Entries**, select SAP\_BUSINESS\_WORKFLOW, and
   activate it.
10. Choose **Save**.

## Results

Your provider button in transaction `SWF_PUSH_NOTIF1` is now green.

## Next Steps

You can proceed to [Configuring Your Application for Push Notifications](587-configuring-your-application-for-push-notifications.md "Configure your application to enable push notifications in the SAP Fiori style for your workflows in SAP Business Workflow.").
