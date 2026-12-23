# General Document Processing
Source: https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/1317b7d3a93c4763a041b49532666fd7/6ae6e4535dd4414de10000000a174cb4.html?locale=en-US&version=2025.001

## Definition

Interface for an extension where the customer’s enterprise-specific requirements for processing documents are implemented.

## Use

You can use one or more methods for implementing the interface. You program the enterprise-specific requirements for the method of the Business Add-In.

## Structure

The interface of the Business Add-In includes the following method:

|  |  |  |
| --- | --- | --- |
| **Method** | **Call** | **Example of a special check** |
| BEFORE\_READ\_DATA | After the main screen **Create, Change, Display** and before reading the data | - Number check - Version determination - Company authorization check |
| AFTER\_READ\_DATA | After the main screen **Create, Change, Display** and before reading the data | - Set the default values - Change data |
| ASSIGN\_NUMBER | When saving | Number determination (instead of routine GET\_NUMBER in program MCDOKZNR) |
| BEFORE\_SAVE | Before saving the document but after calling the internal number assignment | Check the data |
| BEFORE\_DELETE | Before setting the deletion indicator | Enterprise-specific logic when deleting |
| AFTER\_SAVE | After saving the document data | Enterprise-specific logic after saving |
| AFTER\_DETERMINE\_VALID\_VERSION | After determining the valid version | Enterprise-specific determination of the valid versions |

## Integration

You implement the enhancement by using Business Add-In DOCUMENT\_MAIN01.

Used more than once? If yes, where?
