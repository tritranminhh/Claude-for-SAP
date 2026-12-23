# Starting a Task with a Web Form
Source: https://help.sap.com/docs/ABAP_PLATFORM_NEW/a602ff71a47c441bb3000504ec938fea/4f14f0bcc64f411be10000000a42189d.html?locale=en-US&version=202510.001

## Prerequisites

You have developed an Internet Service with the four HTML templates for starting workflows or tasks or executing work items. You have also edited the HTML templates (if necessary) to design your own individual Web form.

## Procedure

1. Open your Internet browser.
2. Call the ITS service. The URL must have the following structure:

   > **Note**
   >
   > **Example**
   > `http://<ITS-Server>/scripts/wgate/<WebTransaction>/!?WEB_FLAG=X&~OkCode=CONT`
   > |  |  |
   > | --- | --- |
   > | `<ITS Server>` | is the name of your Internet Transaction Server. |
   > | `<webtransaction>` | is replaced with the name of your web transaction. |
   > | `WEB_FLAG=X` | is the transaction that is executed using a Web form. |
   > | `~OkCode=CONT` | the initial screen (screen 50) is skipped. |

   The form with the input fields is displayed.
3. Edit the form.
4. Transfer the form to the SAP System using the function provided (usually by clicking a pushbutton).

   A success message is then displayed informing you of the work item ID of the workflow or task started.
