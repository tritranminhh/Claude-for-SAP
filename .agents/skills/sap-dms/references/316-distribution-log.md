# Distribution Log
Source: https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/1317b7d3a93c4763a041b49532666fd7/00e6e4535dd4414de10000000a174cb4.html?locale=en-US&version=2025.001

## Definition

The most important steps in the distribution process are logged here.

## Use

You can follow up each processing step in the distribution process in this log. Apart from being a source of information, you can also perform some distribution activities directly from the distribution log.

- In case of error, you can start the distribution again from the distribution log.
- If the distribution is started automatically by an SAP Business Workflow event, you can decide which part orders really are started.

## Prerequisites

The distribution was started either manually or automatically by an event from SAP Business Workflow.

The user must have the required
[Authorizations](322-authorization-objects-for-document-distribution.md)
.

## Structure

The distribution log is displayed in a list. It contains one or more blocks of information for each distribution package. Each block lists all the part orders contained in that distribution package.

There is an action log for each part order. This action log contains all the steps involved in the part order.

**See also:**
[Displaying the Distribution Log](317-displaying-the-distribution-log.md)

## Integration

You can influence the distribution process directly from the distribution log.

For each part order, you can perform other distribution process activities depending on the status.

**See also:**

[Starting the Distribution from the Distribution Log](318-starting-the-distribution-from-the-log.md)

[Confirming Output and Receipt](319-confirming-output.md)

[Ending a Part Order](321-ending-a-part-order.md)
