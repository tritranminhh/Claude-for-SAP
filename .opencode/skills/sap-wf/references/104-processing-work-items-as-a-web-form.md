# Processing Work Items as a Web Form
Source: https://help.sap.com/docs/ABAP_PLATFORM_NEW/a602ff71a47c441bb3000504ec938fea/4f14f1acc64f411be10000000a42189d.html?locale=en-US&version=202510.001

## Use

It is possible to display the contents of your
Business Workplace in an Internet Browser. You can also use the
Web Workplace. While
**all** of the work items displayed can also be executed in the Business Workplace, only work items for tasks that fulfill certain technical conditions can be started using the Web Workplace.

Work items for
Web Form Tasks can always be executed in the Web Workplace.

## Features

![diagram](images/104-processing-work-items-as-a-web-form-img1.png)

If you execute a work item that represents the Web form task in the
**Web Workplace**, you process the corresponding Web form. When you complete editing, the data is transferred to the SAP System and the work item container of the executed work item is updated. The work item then has the status
**Completed**.

If you execute the same work item in the
**Business Workplace** of the SAP System, editing takes place with the Web transaction that forms the basis of the Web form.
