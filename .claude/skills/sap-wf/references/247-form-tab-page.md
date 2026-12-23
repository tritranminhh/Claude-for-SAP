# Form Tab Page
Source: https://help.sap.com/docs/ABAP_PLATFORM_NEW/a602ff71a47c441bb3000504ec938fea/4f334fdc8e565540e10000000a421937.html?locale=en-US&version=202510.001

## Use

With the specifications you make on this tab page, you define:

- Which form is used in this step
- Which action is performed with the form
- Who the
  responsible agent of the step is

## Prerequisites

If a form is to be created the workflow container must contain a container element that refers to a suitable structure.

## Activities

Make the following settings:

**Step name:**

Give the step a name. This name is used to label the step within your workflow.

**Form type and action**

**Form** is the only
**form type** currently supported.

For the
**action** you specify how the form is to be used in the execution of the step. You cannot make any changes in the form fields for the display variants and approval variants. For both approval variants the form must contain pushbuttons for the decision. When you get the workflow system to create a form, the action chosen is taken into account.

**Form**

Choose the form that is to be used in this step and supports the action required here. If the form does not yet exist, you can get the workflow system to create a form for you. Select
for this. A wizard is called to create the form in which you specify all the data required and choose the container element to which the form is to refer.

The form is saved in the function group defined for this workflow. If a function group has not yet been created for this workflow, the workflow system creates a function group automatically and enters its name in the
[basic data of the workflow](166-version-independent-basic-data-of-a-workflow.md).

You can adapt the layout of the form generated to suit your requirements. For more information on processing the layout, see
[Screen Painter](https://help.sap.com/docs/ABAP_PLATFORM_NEW/a602ff71a47c441bb3000504ec938fea/d1801b50454211d189710000e8322d00.html?locale=en-US&version=202510.001). In particular, you can make the following adaptations:

- Adapt function texts (function module
  **SAP\_WAPI\_FORM\_SET\_FUNC\_TEXTS**)
- Adapt the label of the
  **Form Field** tab page (function module
  **SAP\_WAPI\_FORM\_SET\_TAB\_TITLE**)

**Agent determination**

You process the responsible agents and the
excluded agents for the form step. These specifications only apply to this step and complement the specifications on organizational responsibility. For more information, see
[Defining Responsibilities](187-defining-responsibilities.md).
