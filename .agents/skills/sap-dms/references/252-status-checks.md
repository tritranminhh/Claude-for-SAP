# Status checks
Source: https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/1317b7d3a93c4763a041b49532666fd7/bee6e4535dd4414de10000000a174cb4.html?locale=en-US&version=2025.001

## Definition

Interface for an extension where the customer’s enterprise-specific requirements for status check are implemented.

## Use

You can use one or more methods for implementing the interface. You program the enterprise-specific requirements for the method of the Business Add-In.

## Structure

The interface of the Business Add-In includes the following method:

|  |  |  |
| --- | --- | --- |
| **Method** | **Call** | **Example of a special check** |
| AFTER\_CHANGE\_STATUS | After every status change according to the status checks of the s t a n dard system | Status dependent enterprise-specific checks |
| BEFORE\_LIST\_STATUS | Before the list of possible statuses is displayed | Restriction of the list of possible statuses for the selected status check |

## Integration

You implement the enhancement by using Business Add-In DOCUMENT\_STATUS01.
