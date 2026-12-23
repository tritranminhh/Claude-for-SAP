# Check Part Order (EXIT_SAPLCVV2_002)
Source: https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/1317b7d3a93c4763a041b49532666fd7/52e6e4535dd4414de10000000a174cb4.html?locale=en-US&version=2025.001

## Definition

Function module that is called by customer exit CVDI0006.

This customer exit is checked in the check method of BOR object BUS1082 (function module CVV2\_DDO\_CHECK – check distribution order). The exit is called after an initial order has been created and the INITIATED event has been generated.

## Use

The status of the part order is set to ER (error) if the e\_return parameter returns a value <>0. A special process is implemented in the workflow for part orders that contain errors.

## Structure

The interface is structured as follows:

**Parameters that can be processed in the Function Module**

|  |  |  |  |  |
| --- | --- | --- | --- | --- |
|  | **Parameter** | **Parameter**  value | **Direction** | **Description** |
| exporting | e\_return | 0  <>0 |  | OK  Order part has errors,  do not distribute |
| importing | ddoc\_id |  | → | Part order number |

## Integration

You can enter your company-specific programming logic in the source code of include program zxcvv2u02.
