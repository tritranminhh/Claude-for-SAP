# Managing Attachments
Source: https://help.sap.com/docs/ABAP_PLATFORM_NEW/a602ff71a47c441bb3000504ec938fea/4f2b346bba2018c6e10000000a421937.html?locale=en-US&version=202510.001

## Use

One or more attachments can be assigned to each work item that appears in the Business Workplace's workflow inbox.

Attachments are documents written either with a SAPscript editor (document classes **RAW**, **SCR**) or with a PC application (document classes **DOC**, **URL**, **PPT**, **XLS**, **PDF**,...) and then imported. You can enter new documents as attachments or create attachments from existing files.

## Features

**General**

The attachment is automatically added to the following containers:

- The current work item container
- The workflow container
- All subsequent work item containers

> **Note**
>
> You can define default documents for the individual document classes. For more information, see [Initial Document](https://help.sap.com/docs/ABAP_PLATFORM_NEW/a602ff71a47c441bb3000504ec938fea/4e3943a1f59c35a9e10000000a42189c.html?locale=en-US&version=202510.001).

Attachments can be displayed by the recipients of the subsequent steps. But they cannot be changed and, therefore, have a document character.

> **Note**
>
> **Example**
> A superior who is to make a decision on releasing a budget can enter an attachment justifying their decision. The selected agents of the subsequent steps can display this attachment.

If a work item has attachments, this is indicated by a symbol in the **Attachments** column in the Business Workplace. You can also execute the function for processing an attachment by double-clicking in this column (column header **AN**). If an attachment already exists, it is displayed.

If a work item has attachments, this is indicated by the symbol in the work item display.

**Functions on attachments**

|  |  |
| --- | --- |
| **Display** | Displays the attachment selected in the dialog box **Existing Attachments**. |
| **Create** | Creates a new attachment.  If you want to import an existing document from your PC to the attachment, choose **Import**. |
| **Change** | Displays the selection of **Changeable attachments**. |
| **Delete** | Displays the selection of **Deletable attachments**. |

## Activities

You can access attachment maintenance in the Business Workplace by choosing or the relevant context menu (right-hand mouse button).
