# Forms in Business Workflow
Source: https://help.sap.com/docs/ABAP_PLATFORM_NEW/a602ff71a47c441bb3000504ec938fea/4f34477a0a7b5542e10000000a421937.html?locale=en-US&version=202510.001

## Use

You can use forms to enter data for processing in Business Workflow, or to display and edit data. Using forms also enables users who do not have a SAPGUI installed on their computer to use the SAP System.

## Process

Business Workflow supports the following types of forms:

**Forms as steps in a workflow definition**

These forms are related to a data structure that is saved in the workflow container. Using the
**Forms** step type, you can generate a form from the workflow system with a structure that you can adapt yourself. This form can be used for displaying and editing the form data. It can also contain additional control elements that can be used, for example, for the approval of form content. For more information, see
[Maintenance of a Form Step](246-form-steps.md).

You can also use a form to start a workflow. The workflow system can automatically generate the required form transaction. For more information, see
[Definition of Options for Starting a Workflow](175-definition-of-options-for-starting-a-workflow.md).

If you are using the SAPGUI for HTML, you can execute forms directly in your Web browser.

**Web forms**

Web forms allow users to communicate with the SAP System using the Internet by means of their Web browser. Using the Web forms you can

- Start workflows
- Execute work items

For more information, see
[Integration of Web Forms](97-integrating-web-forms.md).
