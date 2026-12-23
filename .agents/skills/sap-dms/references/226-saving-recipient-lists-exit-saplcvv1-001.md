# Saving Recipient Lists (EXIT_SAPLCVV1_001)
Source: https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/1317b7d3a93c4763a041b49532666fd7/43e6e4535dd4414de10000000a174cb4.html?locale=en-US&version=2025.001

## Definition

Function module that is called by customer exit CVDI0001 when a recipient list is saved and **before** the data is written to the database.

## Use

You cannot change the program logic. You can only change the data in the logic.

## Structure

The interface is structured as follows:

|  | Parameter | Parameter  Value | Direction | Description |
| --- | --- | --- | --- | --- |
| importing | i\_action | I  U | →  → | Create a recipient list  Change a recipient list |
| exporting | e\_return | 0  <>0 |  | OK  Error |
| changing | c\_drzao |  | → | As database structure DRZAO (general data in a recipient list) |

| Table | Description |
| --- | --- |
| T\_DRZA | As database structure CVIDRZA (recipient-document relations) |
| T\_DRZAT | As database structure CVIDRZAT (language-dependent description) |

## Integration

You can enter your company-specific programming logic in the source code of include program `zxcvv1u01`.
