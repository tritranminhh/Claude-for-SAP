# Filter for DMS processes
Source: https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/1317b7d3a93c4763a041b49532666fd7/85e5e4535dd4414de10000000a174cb4.html?locale=en-US&version=2025.001

## Definition

Interface for an enhancement you can use to check enterprise-specific requirements you made in [processes](199-processing-documents-from-document-lists.md). These processes can be integrated into the following functions:

- Find document (transaction CV04N)
- Web scenarios

## Use

You can use one or more methods for implementing the interface. You program the enterprise-specific requirements for the method of the Business Add-In.

## Structure

The interface of the Business Add-In includes the following method:

|  |  |  |
| --- | --- | --- |
| **Method** | **Call** | **Example of a special check** |
| BEFORE\_LIST\_PROCESS | Before displaying the possible processes | Enterprise-specific checks for processes and making processes available |
| BEFORE\_LIST\_STATUS | Currently not implemented |  |

## Integration

You implement the enhancement by using Business Add-In DOCUMENT\_PROC01.
