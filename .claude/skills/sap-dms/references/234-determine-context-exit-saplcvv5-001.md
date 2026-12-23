# Determine Context (EXIT_SAPLCVV5_001)
Source: https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/1317b7d3a93c4763a041b49532666fd7/58e6e4535dd4414de10000000a174cb4.html?locale=en-US&version=2025.001

## Definition

Function module that is called by customer exit CVDI008 if distribution is started by an event.

## Use

The context that is to be used for distribution can be determined here. You can specify a context for an event in Customizing for Document Distribution. If other contexts are also to be included for this event, you must use this customer exit.

The function module is called in the following function modules:

- CVV5\_EVENT\_START\_DISTRIBUTION (start distribution – initiated by an event)

- CVV5\_EVENT\_START\_DIST\_ECM (start distribution when change master record event is released)

## Structure

The interface is structured as follows:

**Parameters that can be processed in the Function Module**

|  |  |  |  |  |
| --- | --- | --- | --- | --- |
|  | **Parameter** | **Parameter**  value | **Direction** | **Description** |
| exporting | e\_return | 0  <>0 |  | OK  Error |
| importing | i\_event  i\_objkey  I\_objtype |  | → | Event (such as SWEINSTOU-  EVENT)  Object key (such as SWEINSTOU-  OBJKEY)  Object type (such as SWEINSTOU-  OBJTYPE) |
| changing | c\_context |  |  | Context |

**Tables Whose Fields can be Processed in the Function Module**

|  |  |
| --- | --- |
| **Table** | **Description** |
| T\_EVENT\_CONTAINER | Event container (structure SWCONT) |

## Integration

You can enter your company-specific programming logic in the source code of include program zxcvv5u02.
