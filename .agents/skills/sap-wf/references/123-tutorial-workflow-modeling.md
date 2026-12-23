# Tutorial: Workflow Modeling
Source: https://help.sap.com/docs/ABAP_PLATFORM_NEW/a602ff71a47c441bb3000504ec938fea/4f349c952acb2786e10000000a42189d.html?locale=en-US&version=202510.001

## Use

This tutorial uses an example in a series of easy-to-follow units to explain the most important tools in **SAP Business Workflow**.

The example used here is based on a scenario for **approving a notification of absence**. At the end of this tutorial, you will have defined and executed a workflow that automatically submits a notification of absence (leave request) to your superior for approval, and informs the requester of the result of the approval process.

You will become familiar with the following areas of **SAP Business Workflow** throughout the course of this tutorial:

- Workflow Builder
- Business Workplace
- Reporting and Analysis Tools

The tutorial is not intended to provide a full description of all functions and concepts. This information is available in the documentation on [SAP Business Workflow](02-sap-business-workflow.md).

This tutorial does not deal with the definition of object types. If you want further information on this subject, work through the tutorial on [Workflow Programming](https://help.sap.com/docs/ABAP_PLATFORM_NEW/a602ff71a47c441bb3000504ec938fea/4f351720148813cfe10000000a42189d.html?locale=en-US&version=202510.001).

## Process

Work through the individual units in this tutorial in the specified order.

Important units are followed by tests that you can use to test what you have learned to date. Make sure you complete these tests.

## Result

**Example - the notification of absence**

The scenario in this example begins with the completion of a leave request by an employee (requester or creator of the notification of absence).

The completed notification of absence is then forwarded automatically to the head of department (employee’s superior).

- If the head of department approves the request, the employee receives a notification and the workflow is terminated.
- If the head of department rejects the request, the employee can decide to revise the request (possibly in accordance with the head of department’s wishes) or withdraw it. If the employee decides to revise it, the notification of absence is resubmitted to the head of department after the revision is made.

![diagram](images/123-tutorial-workflow-modeling-img1.png)

After the approval, other steps such as updating the holiday account or notifying the secretary may be required. These steps are not included in this tutorial.

**All of the units at a glance**

The diagram below shows all of the units in this tutorial. Tests are structured as subordinate lessons and are therefore not part of this diagram.

> **Tip**
>
> This image is interactive. Hover over each area for a description. Click highlighted areas for more information.
> ![diagram](images/123-tutorial-workflow-modeling-img2.png)
