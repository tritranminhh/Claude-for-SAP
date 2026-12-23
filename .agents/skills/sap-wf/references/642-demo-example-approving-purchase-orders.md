# Demo Example: Approving Purchase Orders
Source: https://help.sap.com/docs/ABAP_PLATFORM_NEW/a602ff71a47c441bb3000504ec938fea/124a3cf203d64d3198b5bcc9570f31ac.html?locale=en-US&version=202510.001

This to describe the purchase order approval scenario based on the Enterprise
Procurement Model (EPM) as an example scenario for SAP Business Workflow.

**Use**

The purchase order approval scenario is based on the Enterprise Procurement Model (EPM), which
is a reference application used to showcase SAP NetWeaver example scenarios for demo and
training purposes.

> **Note**
>
> The EPM scenario is used as an example for implementing a workflow scenario with
> the scenario editor in order for the Business Process Specialist to handle
> workflows for these scenarios in the Manage Workflows app.
> For more information, see [Scenario Editor](323-scenario-editor.md "The scenario editor is the modeling environment for the workflow developer to flexibly model and thus prepare an environment for the Business Process Specialist to create workflows with the Manage Workflows app.")
> and [Manage Workflows App](121-manage-workflows-app.md "This is to describe the SAP Fiori App: Manage Workflows.").

The scenario and development objects are provided in the package
`S\_EPM\_STAKEHOLDERS` >
`S\_EPM\_WORKFLOW`.

**Process**

An employee creates a purchase order that has to be approved by his manager before being
processed further. If the order is rejected, the employee receives it back and can do
changes to it, in order to try again having it approved. This step can be repeated until
the manager confirms the purchase order.

![diagram](images/642-demo-example-approving-purchase-orders-img1.png)
