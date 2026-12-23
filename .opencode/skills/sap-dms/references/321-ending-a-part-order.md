# Ending a Part Order
Source: https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/1317b7d3a93c4763a041b49532666fd7/06e6e4535dd4414de10000000a174cb4.html?locale=en-US&version=2025.001

## Use

You can ignore erroneous part orders or part orders that have not yet been sent. These part orders are counted as completed.

## Prerequisites

You can ignore part orders with the following statuses:

- AS (start asynchronously)
- MA (start manually)
- ER (error)
- WO (check output)
- WR (confirm receipt)

## Procedure

1. Select the part order that you want to confirm receipt of.
2. Choose
   **Extras** → **Ignore.**

## Result

The system sets the status of the part order to IG
**(Ignored)**
. No more distribution activities take place.
