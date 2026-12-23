# Update of a BOM (CS000010)
Source: https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/1317b7d3a93c4763a041b49532666fd7/e804c453f57eb44ce10000000a174cb4.html?locale=en-US&version=2025.001

## Use

You use this Business Transaction Event to start additional in-house programs during a BOM update.

> **Note**
>
> For example, you can start up external software to check a BOM against your own consistency rules.

## Features

The function module OPEN\_FI\_PERFORM\_CS000010\_E is called up when the user saves a BOM, but before the system updates the data in the database.

The customer modules are called up using the function module OPEN\_FI\_PERFORM\_CS000010\_E.

All data for the corresponding BOM is transferred to the customer module.

**Constraints**

The interface does not return any data to the standard SAP System.
