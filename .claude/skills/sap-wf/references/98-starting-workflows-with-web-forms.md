# Starting Workflows with Web Forms
Source: https://help.sap.com/docs/ABAP_PLATFORM_NEW/a602ff71a47c441bb3000504ec938fea/4f14f878c64f411be10000000a42189d.html?locale=en-US&version=202510.001

## Use

A Web form is completed by an employee or customer on the Internet and sent to the SAP System.

The corresponding workflow or task for the form is then started in the SAP System. The
**import element** of the workflow or the task container are filled with the form entry data.

## Features

![diagram](images/98-starting-workflows-with-web-forms-img1.png)

When the Web form is processed, a Web-enabled SAP transaction ("Web transaction") is called from a Web page. The transaction is actually called using the
Internet Transaction Server (ITS).

The ITS communicates with the SAP System directly using the SAPGUI interface to support Web transactions.
