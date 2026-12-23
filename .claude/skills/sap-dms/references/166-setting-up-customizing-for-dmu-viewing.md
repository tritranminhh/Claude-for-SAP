# Setting up Customizing for DMU Viewing
Source: https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/1317b7d3a93c4763a041b49532666fd7/c39bbe532789b44ce10000000a174cb4.html?locale=en-US&version=2025.001

**Use**

You define the enterprise-specific settings for Digital Mock-Up Viewing in Customizing for **Document Management**. You call it in the SAP Reference IMG under **Cross-Application Components** → **Document Management**.

Some data is already preset in the standard SAP system. Verify that this data is also correct and complete for your enterprise.

## Special DMU Settings

Carry out the following steps under the structure node **Control Data**:

- **Define Document Type**

  Define a document type that you can use to manage the original application files that you create using the CAD interface. The interface is used when working with CAD drawings and the SAP system. For storing and checking in original application files, we recommend you use the Knowledge Provider.

  Under the structure node **Determine Object Links**, you enter the document assignment for the following entries:

  - STKO\_DOC for the assignment to a BOM header
  - STPO\_DOC for the assignment to a BOM item
- **Maintain Screen for Object Link**

  Screensare already part of the standard SAP system and are required for links to BOM headers and BOM items.

  Verify the following entries or add others to them:

  | Object | Screen |
  | --- | --- |
  | STKO\_DOC (BOM header) | 258 |
  | STPO\_DOC (BOM item) | 257 |
- **Maintain Key Fields**

  Key fields are already part of the standard SAP system and are required for links to BOM headers and BOM items.

  Verify the following entries or add others to them:

  | Object | Field Name |
  | --- | --- |
  | STKO\_DOC (BOM header) | GUIDX |
  | STPO\_DOC (BOM item) | GUIDX |

  More entries (such as transaction codes) are not necessary for these link objects because the data is read internally.

## Settings for Conversion

When you use the CAD interface to transfer CAD data to the SAP system, the CAD files are converted into visual 3D files (such as \*.jt). You define the settings for the conversion process in Customizing for **Conversions**.

For more information about the required settings, see [Customizing for Conversions](154-customizing-for-conversions.md).

## Settings for the Integrated Viewer

You can display your product with the integrated viewer of the standard SAP system. For more information about the required settings, see [Viewer for Displaying Original Application Files](167-viewer-for-displaying-original-application-files-on-sap-gui.md).
