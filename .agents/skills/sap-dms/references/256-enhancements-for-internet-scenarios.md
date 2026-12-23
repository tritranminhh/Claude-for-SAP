# Enhancements for Internet Scenarios
Source: https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/1317b7d3a93c4763a041b49532666fd7/ebe5e4535dd4414de10000000a174cb4.html?locale=en-US&version=2025.001

## Definition

Interface for an enhancement you can use to check enterprise-specific requirements you made in Web scenarios in the area of DMS.

## Use

You can use one or more methods for implementing the interface. You program the enterprise-specific requirements for the method of the Business Add-In.

## Structure

The interface of the Business Add-In includes the following method:

|  |  |  |
| --- | --- | --- |
| **Method** | **Call** | **Example of a special check** |
| FILTER\_FILES | Before transferring document data to the IST | Checks and provision of original application files in the Web scenario |
| GET\_URL |  | Determine URL for checkout in the Web |

## Integration

You implement the enhancement by using Business Add-In DOCUMENT\_WEB01.
