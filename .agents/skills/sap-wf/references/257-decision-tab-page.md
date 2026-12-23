# Decision Tab Page
Source: https://help.sap.com/docs/ABAP_PLATFORM_NEW/a602ff71a47c441bb3000504ec938fea/4f339ebcaf9e553fe10000000a421937.html?locale=en-US&version=202510.001

## Use

With the specifications you make on this tab page, you define:

- The decision text used when the user decision appears to the
  recipient at runtime.
- The decision options offered to the recipient for selection.
- Who the
  responsible agent of the decision is.

## Activities

You make the following specifications to define a decision:

**Decision title**

You can include up to four system fields or expressions from the workflow container in the title as parameters. To do this, you mark the points at which the parameters are to be inserted with placeholders
**&** and enter the expressions in the fields
**Parameter1** to
**Parameter4**.

At runtime, the system replaces the placeholders with the current values.

**Decision options**

For each option, specify a name and a decision text that is displayed to the recipient. All options defined here are outcomes of the step and are transferred with their names to the tab page
**Outcomes**.

**Agent determination**

Define the
responsible agents and the
excluded
**agents**. These only apply to this workflow definition. For more information, see
[Defining Responsibilities](187-defining-responsibilities.md).

> **Note**
>
> If you only make entries on this tab page, a user decision on the basis of the
> decision task supplied by SAP is transferred into the workflow definition.
