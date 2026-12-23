# Before you Classify a Document
Source: https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/1317b7d3a93c4763a041b49532666fd7/99cbea521fbfee2de10000000a423f68.html?locale=en-US&version=2025.001

## Use

You can only classify documents with reference to a class of a class type for which the
**Document** object type (data base table DRAW) is maintained.

## Prerequisites

**Customizing**

At least one
**class type** for documents must be defined in Customizing for the Classification System, by choosing
**Classes** → **Maintain object types and class types**.

In the standard SAP system the following class types are supported for documents:

- 017 - Document management
- 201 - Documents (configurable objects)

**Classification System**

At least one
**class** must be defined for the appropriate class type in the classification system.

This class does not need to have characteristics. However, the values assigned to characteristics are useful search criteria when you search for documents. The system does not have to access the database as often, and the search result is more precisely targeted.

> **Note**
>
> Characteristics and their values are inherited in a class hierarchy. Characteristics that are inherited from superior classes in the hierarchy are displayed as fields on the
> **Basic Data** screen on the SAP GUI, or on the
> **Characteristic Values** tab page on the PLM Web UI.

If you want to define class types yourself, you must:

- maintain the class status, organizational areas and text types
- define the classification status for the document allocations
- maintain object parameters
