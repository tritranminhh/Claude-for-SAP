# Defining General Filters
Source: https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/1317b7d3a93c4763a041b49532666fd7/63e8e4535dd4414de10000000a174cb4.html?locale=en-US&version=2025.001

## Use

Filters define the data that is to be evaluated for the product structure and displayed on the result screen. If several people need the same product data you can set up a general filter. Each user can use these general filters for the product structure explosion.

**See:**[Product Structure Filters](324-product-structure-filters.md)

## Prerequisites

You must have the required authorization to define these general filters in Customizing with Customizing projects (authorization object S\_PROJECT **Authorization for working with Customizing projects** ).

## Procedure

1. Chose the Customizing **Product Structure Browser** under Logistics **General** → **Product Structure Browser** → **Define filter**.
2. You see an overview that contains the general and private filters that are defined for the Product Structure Browser on your enterprise.
3. Select **New entries**.

Define the filter according to the instructions in the implementation guide (IMG) under **Define filter**.

## Result

You have defined a filter that each user can use to explode and display the product structure.

> **Note**
>
> You must [activate the filter](327-activating-deactivating-filters.md) if you wish to see the product structure when using the filter settings.
> Only the objects or relations that you have selected in your filter are checked in the product structure.
