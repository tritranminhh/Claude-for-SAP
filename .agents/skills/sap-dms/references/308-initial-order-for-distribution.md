# Initial Order for Distribution
Source: https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/1317b7d3a93c4763a041b49532666fd7/e7e6e4535dd4414de10000000a174cb4.html?locale=en-US&version=2025.001

## Definition

This is an order that the system generates when the distribution is started. The order is identified by an internal number. This order defines which documents are sent to which recipients.

An initial order is divided into several part orders. A part order stores the unique link between a recipient and a document.

## Use

The distribution order is started by the initial order.

- If the **Immediate distribution** indicator is set, the distribution takes place synchronously. The system starts a distribution order immediately from the initial order.

- If the **Immediate distribution** indicator is **not** set, the distribution takes place asynchronously. The system initiates the distribution order later - for example, if the distribution is started by a background job. It may be that one distribution order is created from several initial orders.

## Structure

The following data, for example, is stored in an initial order:

- Type of Initiation for the Initial Order

Indicator showing whether the order was started manually or automatically by an event from SAP Business Workflow.

- Context
- Initiator
- Indicator showing whether a cover sheet and confirmation of receipt should be sent and whether an check should take place to ensure the document was sent.
- Due date for the return of the documents
- Description

## Integration

As soon as the documents have been distributed, the system initiates the distribution order that will be processed further by SAP Business Workflow.
