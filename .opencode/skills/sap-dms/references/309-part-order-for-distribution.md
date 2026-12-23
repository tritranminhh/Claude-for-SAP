# Part Order for Distribution
Source: https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/1317b7d3a93c4763a041b49532666fd7/eae6e4535dd4414de10000000a174cb4.html?locale=en-US&version=2025.001

## Definition

This order stores information on the 1 to 1 link between a recipient and a document. The system generates this order automatically. The order is identified by an internal number. The system groups together several part orders into one initial order when the document distribution is started.

## Use

Since you can use different distribution types to send documents to several recipients in one initial order, the system needs special data for each individual distribution process. This data is saved in part orders.

## Structure

The following data, for example, is stored in a part order:

- **Recipient Data**

- Recipient type (for example, SAPoffice distribution list) and recipient ID
- Recipient language and number of copies

- **Communication Data**

- Distribution type (if required, entry of a communication address, for example printer)

- **Data on the Distribution Process**

- Medium for the document distribution
- Type of copy
- Initial order ID, distribution order ID, package ID
- Internal status for the processing status
- Time and person involved in creating and changing the part order
- Time and person involved in output and receipt confirmation

## Integration

When a distribution order is initiated, several documents can be allocated to several recipients using the different distribution types. The data for each individual distribution process of a document to a recipient is saved in a part order. The system checks whether each individual part order can be executed. The distribution order can be executed even if some of the part orders are erroneous.

The distribution process that follows for the individual part orders depends on how the distribution was started.

- In a synchronous distribution, all the part orders are grouped together to form a distribution package in which documents of the same distribution type are sent to a recipient. The distribution is controlled by SAP Business Workflow (WS 20000137
  **Process distribution order package**
  ).
- In the following processing situations, the system creates individual part orders that are not allocated to any distribution order package:

- Distribution started automatically by an event from SAP Business Workflow.

You must start the distribution for these part orders manually from the distribution log.

- Asynchronous distribution (
  **Immediate distribution**
  indicator is not set).

You can either start the distribution for these part orders manually from the distribution log, or it is started by a background job.

You can follow the processing status of each part order in the
[Distribution Log](317-displaying-the-distribution-log.md)
.
