# ITS Access (EXIT_SAPLCVVW_001)
Source: https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/1317b7d3a93c4763a041b49532666fd7/5be6e4535dd4414de10000000a174cb4.html?locale=en-US&version=2025.001

## Definition

Function module that is called by customer exit CVDI0009 if the original application file is to be accessed via the Internet Application Server (ITS).

## Use

Additional authorizations, for example, can be checked in this customer exit.

The exit is called in function module CVVW\_GET\_ORIGINAL (read original application file from application server).

## Structure

The interface is structured as follows:

**Parameters that can be processed in the Function Module**

|  |  |  |  |
| --- | --- | --- | --- |
|  | **Parameter** | **Direction** | **Description** |
| importing | e\_doknr  i\_dokar  i\_doktl  i\_dokvr  i\_filename  i\_ddoc\_id  i\_application | → | Document number  Document Type  Document part  Document version  File name on application server  Part order number  Workstation application |

**Interface Parameters for Exceptions**

|  |  |
| --- | --- |
| **Parameter** | **Description** |
| ERROR | Error situation |

## Integration

You can enter your company-specific programming logic in the source code of include program zxcvvwu01.
