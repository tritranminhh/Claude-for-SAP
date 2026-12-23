# Create Distribution Order (EXIT_SAPLCVV2_001)
Source: https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/1317b7d3a93c4763a041b49532666fd7/4fe6e4535dd4414de10000000a174cb4.html?locale=en-US&version=2025.001

## Definition

Function module that is called by customer exit CVDI0005.

This customer exit is checked in the create method of BOR object BUS1082 (function module CVV2\_DDO\_CREATE – create distribution order). The exit is called after an initial order has been created and the INITIATED event has been generated.

## Use

The distribution order parameters can be modified in the include. Individual part orders that are not relevant for distribution can be deleted from the table. Status **IG** or **ER** must be set in the customer exit for these part orders. You can use function module CVV3\_DDOC\_SET\_READY (set part order status) for this purpose.

## Structure

The interface is structured as follows:

**Parameters that can be processed in the Function Module**

|  |  |  |  |  |
| --- | --- | --- | --- | --- |
|  | **Parameter** | **Parameter**  value | **Direction** | **Description** |
| exporting | e\_return | 0  <>0 |  | OK  Error |
| changing | c\_drzo |  | → | As database structure DRZO  (distribution order data) |

Tables Whose Fields can be Processed in the Function Module

|  |  |
| --- | --- |
| **Table** | **Description** |
| T\_DDOC | List of part order numbers (structure: CVIORDERCOMP) |

## Integration

You can enter your company-specific programming logic in the source code of include program zxcvv2u01.
