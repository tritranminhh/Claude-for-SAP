# Unit 14/15: Define Task “Send Notification” and Integrate Activity Step Type
Source: https://help.sap.com/docs/ABAP_PLATFORM_NEW/a602ff71a47c441bb3000504ec938fea/4f30eb4483c51618e10000000a42189b.html?locale=en-US&version=202510.001

## Use

You have created a complete workflow with which a notification of absence can be created, revised, and approved.

In this unit, you will insert a step in the workflow definition that sends a notification to the requester after the request has been approved.

## Procedure

Start the Workflow Builder and open your workflow definition in change mode. Proceed as described in [Unit 7: Integrate Activity Step Type](131-unit-7-integrate-activity-step-type.md).

A separate step type is available for the sending of mails.

1. Select the outcome **Approved** of the step **Check notification of absence** and choose **Create** in the context menu.

   The dialog box **Select step** is displayed.
2. Choose **Send mail**.

   The step definition is then displayed. The input fields required for sending a mail are found on the tab page **Mail**.
3. Due to the fact that the mail is to be sent to the requester (the workflow initiator), you do not need to change the standard settings. Despite this, choose the entry **Workflow initiator** in the field **Recipient type**.

   When entering a recipient, you must first select a recipient type. The entries have the following meanings:

   - **Workflow initiator**: Choose this entry if only the workflow initiator is to receive a mail. The recipient type is automatically set to **Organizational object** and the expression `&_WF_INITIATOR&` is entered in the field **Recipient**. These entries are the standard settings.
   - **Organizational object**: You must enter an Organizational object in the field **Recipient** or choose an expression that contains one or several organizational objects. Use the F4 input help when making the entries. When you enter an expression, the system automatically creates a container element in the task container and adds the binding definition.
   - **E-Mail address**: In the field **Recipient**, enter either an e-mail address directly or by using the F4 input help, select a container element from the workflow container that contains one or several Internet addresses at runtime. The corresponding expression is entered. The system automatically creates a container element in the task container and adds the binding definition.
4. Enter the following text for the mail subject:

   `<Your leave request was accepted>`
5. Enter the following text that the system is to send to the requester if the request is approved:

   `<Dear colleague,`

   `Your leave request number &AbsenceForm.Number& from &AbsenceForm.CreateDate& was approved on &AbsenceForm.ApprovDate& by &AbsenceForm.Approver.Name&.>`

   If you want to include an expression that is to be replaced at runtime, choose. Choose the expression from the container elements of the workflow container. The system automatically creates a container element in the task container and adds the binding definition.
6. Choose.

   The system automatically creates the required task for this step. You have to enter the abbreviation and name of this task.
7. Enter the basic data for the task:

   - **Abbreviation**: **ini**`_bentxt`>
   - **Name**: `Notification request accepted (`**ini**`)`>

   In the **Create Object Directory Entry** dialog box, choose Local object.

**Activating the workflow definition**

- Choose.

  The workflow definition is checked, saved, and, provided it does not contain any errors, activated. The system displays a message if problems are encountered during the test.

**Test**

Test your workflow definition in the usual way.

You receive a mail when your "superior" has approved your "notification of absence". You find the mail in your Business Workplace in the folder **Inbox** → **Unread Documents**.

Next Steps

Go to unit [Fifth Test](143-fifth-test.md)
