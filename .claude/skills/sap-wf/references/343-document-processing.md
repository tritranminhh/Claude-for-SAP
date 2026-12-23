# Document Processing
Source: https://help.sap.com/docs/ABAP_PLATFORM_NEW/a602ff71a47c441bb3000504ec938fea/4f3df9c370421617e10000000a42189b.html?locale=en-US&version=202510.001

## Use

You can use a document in the following ways in **SAP Business Workflow**:

- Send it as a "mail" from a workflow
- Create, display, or edit it in a workflow step
- Add it to a workflow as an attachment

## Features

**Sending or displaying a text created at definition time**

A text entered at definition time of a workflow and supplemented at runtime with information from the context of the workflow can be [sent as a mail](240-mail-transmission.md), and is displayed in the [work item preview](240-mail-transmission.md) of the Business Workplace.

**Adding a document to a workflow as an attachment**

A document can be [assigned to a workflow](74-managing-attachments.md) as an attachment. The recipients of the work items in this workflow can display this attachment in the work item preview.

**Processing standard texts in a workflow**

A SAP**script** document can be [created, edited, or displayed](344-processing-sapscript-texts-as-a-step-in-the-workflow.md) in a workflow step. It can be supplemented with information from the task container.
