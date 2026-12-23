# Prepare Email Notifications
Source: https://help.sap.com/docs/ABAP_PLATFORM_NEW/a602ff71a47c441bb3000504ec938fea/78be3b3d2cfe42f196b3a455f50968f5.html?locale=en-US&version=202510.001

Email notifications are relevant in several workflow related use cases.

## Maintaining Email Templates

Before the templates can be used by a workflow modeler (see [Configure Email Notifications](https://help.sap.com/docs/ABAP_PLATFORM_NEW/a602ff71a47c441bb3000504ec938fea/dbaacfbbdbf34cbc87b74f8673b6b096.html?locale=en-US&version=202510.001 "Email notifications are relevant in several workflow related use cases.")), you must ensure that templates
are available and configured for usage. They must be copied with the app
Maintain Email Templates. For more information, see [Maintain Email Templates](https://help.sap.com/docs/ABAP_PLATFORM_NEW/a602ff71a47c441bb3000504ec938fea/b5670aaaa2364a29935f40b16499972d.html?locale=en-US&version=202510.001). The app also offers to
customize the templates (with own texts, logos and so on). A prerequisite is that
the extensibility is enabled for this system.

## Transporting E-Mail Template Copies

The copies of e-mail templates must be transported manually. If the copies are not
available on the target system, the sending of the mail templates will fail on the
target system. If the transport of the email template copies is forgotten, then
emails will not be sent, and the name of the configured template will be displayed
as empty in the Workflow definition and workflow reuse component.
