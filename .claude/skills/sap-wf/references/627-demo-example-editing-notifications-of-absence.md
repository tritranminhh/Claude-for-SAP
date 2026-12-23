# Demo Example: Editing Notifications of Absence
Source: https://help.sap.com/docs/ABAP_PLATFORM_NEW/a602ff71a47c441bb3000504ec938fea/4f4108a4dd89535ce10000000a421937.html?locale=en-US&version=202510.001

## Use

This SAP workflow demonstrates how to process a notification of absence.

It can be used as an example for demonstrating workflow functions, and is particularly suitable for training.

## Process

An employee enters a notification of absence (leave request) in the SAP system by filling out the relevant input template.

The direct superior of the applicant is responsible for approving or rejecting the notification of absence. The SAP system determines the direct superior automatically on the basis of the organizational plan maintained.

If the request is approved the applicant is notified by mail:

If the request is not approved, the applicant is informed and can decide whether to withdraw the notification of absence or revise it. If the superior has given reasons for the rejection in an **attachment**, the applicant can take these into consideration.

![diagram](images/627-demo-example-editing-notifications-of-absence-img1.png)

If the applicant revises the request, it is submitted to the superior for approval again. The applicant can also add an attachment, which can then be accessed by the superior.

This cycle is repeated until either the superior approves the leave request or the applicant withdraws it.

The applicant can find out the current processing status at any time by looking in their workflow outbox.
