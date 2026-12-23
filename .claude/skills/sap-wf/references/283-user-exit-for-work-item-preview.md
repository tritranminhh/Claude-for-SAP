# User Exit for Work Item Preview
Source: https://help.sap.com/docs/ABAP_PLATFORM_NEW/a602ff71a47c441bb3000504ec938fea/9d6272076c4b42639687067e69f6082b.html?locale=en-US&version=202510.001

## Use

This
user exit gives SAP developers the opportunity to adapt the
work item preview in the
Business Workplace to suit customer-specific requirements.

It is therefore possible to:

- Retain the standard preview, but add graphics (for example the company logo) or texts to it.
- Replace the standard preview with your own HTML document.
- Execute simple transactions in the review area of the Business Workplace.

The function module
`SWL0_PREVIEW_EXIT_TEMPLATE` is available for reference when using this interface.

> **Note**
>
> **Example**
> Under
> **Tools** → **Business Workflow** → **Development** → **Environment** → **Start Demo Workflows**, you can start the SAP workflow template
> **Demo for user exit on WI preview** (WS70000640).
> This workflow shows you the options available by using this user exit.
> The SAP workflow
> **Demo for WI execution in preview** (WS70000645) demonstrates the options for work item execution within the work item preview.
> Also see
> [Demo and Test Workflows](146-demo-and-test-workflows.md).

For more information see SAPNet in the SAP Business Workflow Media Center under System documentation.
