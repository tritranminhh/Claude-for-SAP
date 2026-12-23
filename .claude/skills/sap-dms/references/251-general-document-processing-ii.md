# General Document Processing (II)
Source: https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/1317b7d3a93c4763a041b49532666fd7/5ae8e4535dd4414de10000000a174cb4.html?locale=en-US&version=2025.001

## Definition

Interface for an enhancement you can use to check menu enhancements at the PAI time point.

These checks take place in the following processing situations:

- Create document (CV01N)
- Change document (CV02N)
- Display document (CV03N)

## Use

You can use one or more methods for implementing the interface. You program the enterprise-specific requirements for the method of the Business Add-In.

## Structure

The interface of the Business Add-In includes the following method:

|  |  |  |
| --- | --- | --- |
| **Method** | **Call** | **Example of a special check** |
| D100\_BEFORE\_PAI | Before the actual PAI of the screen 100 | Enterprise-specific checks when selecting a function in DMS |
| D101\_BEFORE\_PAI | Before the actual PAI of the screen 101 | Enterprise-specific checks when selecting a function in DMS |
| D100\_PAI\_CU1 | PAI for menu enhancement 1 (+D100\_CU1) screen 100 | Menu enhancement for the initial screen of document processing |
| D100\_PAI\_CU2 | PAI for menu enhancement 1 (+D100\_CU1) screen 100 | Menu enhancement for the initial screen of document processing |
| D100\_PAI\_CU3 | PAI for menu enhancement 1 (+D100\_CU1) screen 100 | Menu enhancement for the initial screen of document processing |
| D101\_PAI\_CU1 | PAI for menu enhancement 1 (+D100\_CU1) screen 101 | Menu enhancement for the initial screen of document processing |
| D101\_PAI\_CU2 | PAI for menu enhancement 1 (+D100\_CU1) screen 101 | Menu enhancement for the initial screen of document processing |
| D101\_PAI\_CU3 | PAI for menu enhancement 1 (+D100\_CU1) screen 101 | Menu enhancement for the initial screen of document processing |

## Integration

You implement the enhancement by using Business Add-In DOCUMENT\_MAIN02.
