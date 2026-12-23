# Mail Transmission
Source: https://help.sap.com/docs/ABAP_PLATFORM_NEW/a602ff71a47c441bb3000504ec938fea/4f3077f784f318c8e10000000a42189e.html?locale=en-US&version=202510.001

## Use

You use this step type to send a mail to different recipients. You define the text and subject of the mail when defining the step. You can use variables in the text, which are filled from the task container at runtime.

This step type replaces the wizard
**Include "Send mail"**.

In the workflow definition such a step type is represented with the symbol
.

## Process

The step definition is spread across several tab pages. To define an executable step, you only have to complete the tab page
**Mail**. You enter the recipients and the text of the mail on this tab page. During step definition, the system requests an
**abbreviation** and a
**name** for a new task, which the system creates and assigns to the step.

## Result

The system creates a task automatically, which sends the mail. The text to be sent is stored with the task. The system creates the variables used within the step definition in the task container and defines a binding from the workflow container to the task container for them.

The tab page
**Change Data** displays when the step was last changed, and by whom.
