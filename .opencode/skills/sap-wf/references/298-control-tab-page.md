# Control Tab Page
Source: https://help.sap.com/docs/ABAP_PLATFORM_NEW/a602ff71a47c441bb3000504ec938fea/4f30207c85245541e10000000a421937.html?locale=en-US&version=202510.001

## Use

You define the event or condition for which the wait step waits on this tab page.

## Activities

**Wait for event**

When waiting for an event, you can also use a correlation (see also:
[Correlation of Objects](https://help.sap.com/docs/ABAP_PLATFORM_NEW/a602ff71a47c441bb3000504ec938fea/4f3a127860a818c9e10000000a42189e.html?locale=en-US&version=202510.001)).

**Container element**

Container element In this step, the workflow waits for an event created by a specific object. As this is not yet known at definition time, you specify a container element of the workflow container, which will contain an object reference at runtime. The workflow system uses this information to automatically define the
Instance Linkage at runtime, and then activates it.

If you want to wait for an XML message that is specific to this workflow, you have to use the corresponding
workflow proxy as the container element.

**BOR object type or class**

Here the workflow system automatically enters the type of the object referred to in the container element.

**Event**

Choose the event to be waited for in this step. The event must be defined for the object type in the
**Business Object Repository**, or for the ABAP class.

**Number of events**

You enter how many times the same event must occur for execution of the workflow to be continued. This field is predefined with
`0001` if a condition for the condition of execution is entered on the
**Conditions** tab page.

**Binding**

Process the
[binding definition from the event container](339-binding-definitions-from-event-container.md) to the workflow container if you want to use information supplied with the event in the workflow. Choose
. If the event for which the workflow waits occurs more than once, the binding is also executed more than once (each time the event occurs). A binding definition is not generally required.

**Wait for Condition**

Define the condition required using the
[condition editor](180-condition-editor.md).

**Wait for Event Via Workflow**

Select the event for which the wait step is to wait via the workflow. You must define the event in the
[version-dependent basic data of the workflow](167-version-dependent-basic-data-of-a-workflow.md).

When waiting for an event via the workflow you can also use a correlation (see also:
[Correlation of Objects](https://help.sap.com/docs/ABAP_PLATFORM_NEW/a602ff71a47c441bb3000504ec938fea/4f3a127860a818c9e10000000a42189e.html?locale=en-US&version=202510.001)).

**Local Event**

Local Event Select the local event required. You define the local event in the
[version-dependent basic data of the workflow](167-version-dependent-basic-data-of-a-workflow.md). You can use an
[event creator](294-event-creator.md) or an event that you define in the version-specific basic data for the workflow to trigger the local event.

**General Specifications**

The following information is dependent on the type of event:

**Name**

Enter the ID of the outcome of the wait step, with which processing is to be continued after the event occurs.

**Not in workflow log**

Set this indicator if entries for this step are neither to be displayed in the
[standard workflow log](68-workflow-log-standard-view.md) nor in the
[graphical workflow log](68-workflow-log-standard-view.md).
