# Checking the Attributes of the Document Key
Source: https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/1317b7d3a93c4763a041b49532666fd7/fae5e4535dd4414de10000000a174cb4.html?locale=en-US&version=2025.001

## Definition

Interface for an enhancement you can use to check enterprise-specific requirements you made in attributes.

The following attributes can be checked:

- Document number
- Document version
- Document part

You can also determine the last and next version number.

## Use

You can use one or more methods for implementing the interface. You program the enterprise-specific requirements for the method of the Business Add-In.

## Structure

The interface of the Business Add-In includes the following method:

|  |  |  |
| --- | --- | --- |
| **Method** | **Call** | **Example of a special check** |
| DOCNUMBER\_CHECK | Directly before the standard check in DMS | Enterprise-specific check for document number |
| DOCVERSION\_CHECK | Directly before the standard check in DMS | Enterprise-specific check for document version |
| DOCPART\_CHECK | Directly before the standard check in DMS | Enterprise-specific check for document part |
| DOCVERSION\_GET\_NEXT | When creating a new version for determining the template (source) document. | Enterprise-specific report of the last version |
| DOCVERSION\_GET\_LAST | When creating a new version for determining the next template (source) document. | Enterprise-specific report of the next version |

## Integration

You implement the enhancement by using Business Add-In DOCUMENT\_NUMBER01.
