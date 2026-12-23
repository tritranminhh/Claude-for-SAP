# Demo and Test Workflows
Source: https://help.sap.com/docs/ABAP_PLATFORM_NEW/a602ff71a47c441bb3000504ec938fea/4f244adfb4a118c5e10000000a421937.html?locale=en-US&version=202510.001

## Use

You use these workflows to test the workflow system and familiarize yourself with certain functions. For the latter, you process the individual steps of the workflow in the Workflow Builder.

> **Note**
>
> You can display all available demo and test workflows in the
> **My Workflows and Tasks** tray in the Workflow Builder. To do this, change the search area and set the corresponding flag on the tab page
> **Miscellaneous**.

## Features

**Start demo workflows**

When you choose this function, the system displays the standard environment for
[starting workflows](469-starting-workflows-manually.md). The workflows listed demonstrate certain SAP Business Workflow functions, such as the
[user exit for the work item preview](221-user-exit-for-work-item-preview.md) or the
[Workflow Toolbox](221-user-exit-for-work-item-preview.md).

The individual workflows are explained on the right-hand side of the screen.

> **Note**
>
> For more examples, see
> [Examples for SAP Business Workflow](221-user-exit-for-work-item-preview.md).

**Start test workflows**

When you choose this function, you also go to the standard environment for
[starting workflows manually](469-starting-workflows-manually.md). You can use this workflow to test the workflow system.

The individual workflows are explained on the right-hand side of the screen.

**Demo: Embedded inbox**

You can use this function to demonstrate the features of an
**embedded** workflow inbox, workflow outbox, or workflow resubmissions.

**Demo: Fill out notification of absence**

You can use this function to create a
**notification of absence**. From a technical point of view, you execute the method
`Create` of the object type
`Formabsenc`. You can use this function, for example, if you have implemented a workflow that is started when a notification of absence is created.

## Activities

Start the test workflows by choosing
**Tools** → **Business Workflow** → **Development** → **Environment** → **Start Test Workflows**. You can access all other functions by choosing
**Tools** → **Business Workflow** → **Development** → **Demo**.
