# General Settings
Source: https://help.sap.com/docs/ABAP_PLATFORM_NEW/a602ff71a47c441bb3000504ec938fea/4f3ab4c460a818c9e10000000a42189e.html?locale=en-US&version=202510.001

## Use

You have the option of defining general settings. This generally applies for notifications.

|  |  |  |
| --- | --- | --- |
| **Parameter** | **Description** | **Example/Format/Default Setting** |
| ADRESS\_PRIO\_AUTO\_FORW | Priority for determining the e-mail addresses from the entries in SAPoffice to be used in automatic forwarding | Default: 2 |
| ADRESS\_PRIO\_CAM | Priority for determining e-mail addresses from central user management | Default: 1 (highest priority level) |
| ADRESS\_PRIO\_CUM | Priority for determining e-mail addresses from other sources |  |
| ADRESS\_PRIO\_ESS | Priority for determining e-mail addresses from HR user management | Default: 3 |
| INBOX\_LINK\_CAPTION | ID for the link text or the attachment label that is inserted in the message and used to access the SAP Workflow inbox.  You can define your own text in the **Object Navigator** (transaction SE80) in the message maintenance for your own class. | Default: NASWN087 |
| INBOX\_LINK\_URL | Link to SAP Workflow inbox that is inserted in the message. The link can navigate to either the UWL (**Universal Work List**) or SAP Workflow inbox in the SAP GUI for HTML. | http://... |
| MAX\_PROB\_CLASS | Messages problem class up to which messages are to be written to the log.  To display the log, choose the icon. | For example, if you choose 3, messages in class 4 (trace information) are not written to the log. This enables you to reduce the number of messages in the log. |
| REQUESTED\_STATUS | Send status of the message sent externally that is to be requested by the recipient mail system.  If you want to use parameter STATUS\_MAIL to specify that you want to receive an e-mail for a particular status, you must at least request the required status. See also: STATUS\_MAIL | If you select A (all statuses), you can select the following values under STATUS\_MAIL:  A (all statuses)  E (error status only)  If you select E (error status only), you can select the value E (error status only) under STATUS\_MAIL. |
| SAPLOGON\_ID | Generic ID that is required for Single Sign-On. Ensure that all users who are to receive notifications use this ID in the SAP Logon. If the ID specified here is not identical to the ID in a user’s SAP Logon, then the user must log on to the system separately to display or execute a work item. | Format:  `<Systemname>`  Application group name  Example:  `ABC[SSO]` |
| SENDER\_ADDRESS\_INT | Sender address for Internet e-mail, which is displayed in messages. |  |
| SENDER\_NAME\_INT | Sender name, which is displayed in messages. | Example:  `Business Workflow` |
| STATUS\_MAIL | Send status of the message sent externally about which the administrator is to be informed by e-mail. | For example, if you select E here, you will only receive an e-mail for error statuses.  See also: REQUESTED\_STATUS |
| SUBJECT\_WF\_INBOX  SUBJECT\_WF\_INDIV  SUBJECT\_WF\_MULTI | Text ID that is displayed as the message subject.  SUBJECT\_WF\_INBOX: For messages that contain all notifications of a category.  SUBJECT\_WF\_INDIV: For messages that contain just one notification. The default setting for the text has a placeholder for the work item text.  SUBJECT\_WF\_MULTI: For messages that can contain multiple notifications.  You can define your own text in the **Object Navigator** (transaction SE80) in the message maintenance for your own class.  In **SAPOffice** the length of the subject text is limited to 50 characters. Subject texts longer than 50 characters are abbreviated but the full text is still visible in the message, title, or link text. | Default:  NASWN070  NASWN071  NASWN072 |
| TEXT\_... | IDs for standard texts that are generated in notifications. You can create your own texts using the document maintenance function (transaction SE61, Texts in Dialog). | See also: [Defining the General Settings](551-defining-the-general-settings.md) |
| WD\_HOST | Server for calling WebDynpro applications that are used for accessing the SAP Workflow inbox and displaying or executing work items. If, in transaction SWFVMD1, it is defined that work items are displayed or executed by using a WebDynpro application, this parameter must be set. | http://servername |
| WG\_HOST | ITS server (**Internet Transaction Server**) for calling the SAP GUI for HTML that is used for accessing the SAP Workflow inbox and displaying or executing work items by means of a Web browser. | http://servername |
| WI\_FORWARD\_VIA\_MAIL | A recipient can execute a forwarded work item when they are a possible agent. The recipient does not need to be a selected agent (selected agents are those agents who have the work item in their inbox). |  |
