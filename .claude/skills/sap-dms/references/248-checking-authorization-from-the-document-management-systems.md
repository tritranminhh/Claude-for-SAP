# Checking Authorization from the Document Management Systems
Source: https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/1317b7d3a93c4763a041b49532666fd7/aee5e4535dd4414de10000000a174cb4.html?locale=en-US&version=2025.001

## Definition

Interface for an enhancement that the customer can use to extend the authorization check of the standard SAP System to include enterprise-specific authorization checks.

## Use

You program the enterprise-specific authorization checks for the method of the Business Add-In.

## Structure

The interface of the Business Add-In includes the following method:

|  |  |  |
| --- | --- | --- |
| **Method** | **Call** | **Example of a special check** |
| CHECK\_AUTHORITY | After checking the authorization of the following authorization objects:  C\_DRAW\_TCD  C\_DRAW\_TCS  C\_DRAW\_DOK | Enterprise-specific logic when deleting |

## Integration

You implement the enhancement by using Business Add-In DOCUMENT\_AUTH01.
