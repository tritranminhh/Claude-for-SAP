# Document Part and Version (EXIT_SAPLCVV1_004)
Source: https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/1317b7d3a93c4763a041b49532666fd7/4ce6e4535dd4414de10000000a174cb4.html?locale=en-US&version=2025.001

## Definition

Function module that is called by customer exit CVDI0004. This function module is used to determine the key fields "document part" and "version" for the document to be distributed.

The customer exit is called when distribution is started for the recipient list (transaction CV17).

## Use

The last version released is determined and proposed as a default for all documents in the recipient list. To determine a different version, enter your own logic for determining the version in the include.

## Structure

The interface is structured as follows:

**Parameters that can be processed in the Function Module**

|  |  |  |  |  |
| --- | --- | --- | --- | --- |
|  | **Parameter** | **Parameter value**  Result | **Direction** | **Description** |
| importing | e\_doktl  e\_dokvr  e\_return | 0  <>0 | → | Document part  Document version  OK  Error |
| exporting | i\_doknr  i\_dokar |  |  | Document number  Document Type |

## Integration

You can enter your company-specific programming logic in the source code of include program zxcvv1u04.
