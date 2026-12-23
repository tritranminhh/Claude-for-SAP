# Web Activity
Source: https://help.sap.com/docs/ABAP_PLATFORM_NEW/a602ff71a47c441bb3000504ec938fea/4f370bddf5d95541e10000000a421937.html?locale=en-US&version=202510.001

## Use

You use this step type to send an XML document from the workflow to another system. The recipient can process the XML document according to their requirements. This XML document can start a workflow in another system for example.

If the receiver is also a SAP System, a service is available, which can be used to start a Business Workflow automatically.

In the workflow definition such a step type is represented with the symbol.

## Prerequisites

The SAP System must be appropriately configured for a workflow containing this step type to be executed. For more information, see [Defining the Web Server](591-defining-the-web-server.md).

## Process

The maintenance is spread across several tab pages. You can process properties on them, such as:

- [Call Options](228-call-tab-page.md)
- Deadline monitoring

The order of the tab pages defines the recommended sequence of processing. To create an executable Web activity, you only have to process the tab page **Call**.

## Result

The system inserts a step of the type **Web activity** into the workflow definition. To ensure the consistency of the workflow definition, all active outcomes are inserted with the actual step. The system adds a branch to the workflow definition for each outcome. To ensure the consistency of the block structure, all branches created are brought together before the next step of the workflow definition.

The tab page **Change Data** displays when the step was last changed, and by whom.
