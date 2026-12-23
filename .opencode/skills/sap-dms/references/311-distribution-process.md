# Distribution Process
Source: https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/1317b7d3a93c4763a041b49532666fd7/27e8e4535dd4414de10000000a174cb4.html?locale=en-US&version=2025.001

## Areas of Usage

One or more documents of different document types (for example, SAP mail, fax) from the document management system (DMS) are sent to one or more recipients in several processing steps.

## Prerequisites

1. You must make the required settings in Customizing for the **Document Management****System,** under **Document distribution**.
2. You must have defined the recipient or recipient lists that you want to send the documents to.
3. **See also:**[Starting Distribution by an Event](314-starting-distribution-by-an-event.md)
4. The distribution process is controlled by events from SAP Business Workflow. All the necessary event type linkages must be activated for this. You can make the activation for all the events required in one step in Customizing, under **Document distribution** → **General settings** → **SAP Business Workflow** → **Activate event type linkage** → **.**

## Process

You can either start the distribution manually, or it is triggered automatically by an SAP Business Workflow event. Irrespective of how you started the distribution, the system creates the event BUS1082 (distribution order) - INITIATED (created). This event causes the next distribution step to take place:

- If you start the distribution manually, you can either enter a context that you limit your choice of recipient lists with, or you use the standard recipient list.
- If the distribution is started by a workflow event, the system determines the standard recipient list for the documents. The context is determined according to your settings in Customizing.

If you start the distribution manually, you can enter one or more documents. For the distribution process, the system creates one part order for each document and recipient.

The individual part orders are grouped together for each recipient and distribution type to form distribution order packages. The system performs the distribution according to the settings for the distribution type. This distribution type can, for example, support a cover sheet, a check whether the document has been sent, or a confirmation of receipt.

When the individual distribution order packages have been successfully sent, this is confirmed internally in the distribution order.

## Result

The system logs all the distribution steps in a distribution log. You can check the processing status of a part order at any time.

If a distribution order was triggered by an event from SAP Business Workflow, the person responsible must start the distribution order manually from the [Distribution Log](317-displaying-the-distribution-log.md). This means that you can make an additional check to see which distribution processes are started.
