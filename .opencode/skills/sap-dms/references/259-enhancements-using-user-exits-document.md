# Enhancements Using User Exits (Document)
Source: https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/1317b7d3a93c4763a041b49532666fd7/5fe6e4535dd4414de10000000a174cb4.html?locale=en-US&version=2025.001

## Use

In Customizing for **Document Management**, you can use user exits to create enterprise-specific enhancements and extensions for editing documents. You can also use them to enhance the standard SAP system with enterprise-specific checks or replace standard ones.

## Integration

The enterprise-specific checks can be integrated by means of the ABAP workbench. Unlike customer exits, you can use user exits to access program parts and data objects in the standard system.

Some upgrades and support packages will however overwrite the modifications and they must be reentered later on.

> **Note**
>
> Verify after an upgrade whether enterprise-specific functions still exist or whether they cause conflicts.

## Features

The following overview lists the options for customer-specific changes. The documentation is in the IMG of each activity.

| Function | Activity in the Document Management IMG | Notes and References to the SAP Library |
| --- | --- | --- |
| Create alternative screen | **Control Data** → **Define Document Types** (detail screen) | The alternative screen is only read by the **old** transactions CV01 to CV03. |
| Document number assignment | **Control Data** → **Define Document Types** (detail screen) | **See:**[Document Number](29-document-number.md) |
| Setting enterprise-specific additional fields | **Control Data** → **Define Document Types** (detail screen) | **See:**[Additional Data for a Document](274-additional-data-for-a-document.md) |
| Enhancing the object link | **Control Data** → **Define Document Types** → **navigation step Determine Object Link** | **See:**[Adding Other Objects](65-adding-other-objects.md). |
| Executing a workflow task | **Control Data** → **Define Document Types** → **Define Document Status** | **See:**  [Overview of Additional Functions after Status Changes](58-overview-of-additional-functions-after-status-changes.md)  Processing a Document Info Record (CA-DMS) |
| Executing enterprise-specific program routines | **Control Data** → **Define Document Types** → **Define Document Status** | **See:**[Overview of Additional Functions After Status Changes](58-overview-of-additional-functions-after-status-changes.md) |
