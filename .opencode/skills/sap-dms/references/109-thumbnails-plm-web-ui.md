# Thumbnails (PLM Web UI)
Source: https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/1317b7d3a93c4763a041b49532666fd7/65bf03533952a62fe10000000a4450e5.html?locale=en-US&version=2025.001

## Use

You can display a thumbnail of a graphical file. You can visualize the content of an original application file without starting the workstation application that was used to create the graphical file.

## Prerequisites

**Converter**

The SAP 3D Visual Enterprise Generator creates the thumbnails. You organize the conversion process according to your enterprise-specific requirements. When you select the converter, make sure that it is able to convert the source format of an original application file into the target format of a thumbnail.

For more information about the SAP 3D Visual Enterprise Generator, see
[Viewer for Displaying Original Application Files on PLM Web UI](141-viewer-for-displaying-original-application-files-on-plm-web.md).

**Customizing**

In Customizing for
**Document Management** under
**General Data** → **Define Workstation Application**, you have maintained the workstation application that is to display the thumbnails for the selected document type.

**Document Info Record**

After you have created a thumbnail for the graphical original application file using the converter, you then have to create this thumbnail as an original application file in the document info record.

## Activities

You can display thumbnails in the following processing situations:

- **Display Document**

  If a thumbnail exists for an original application file, it is automatically displayed in the header of the data sheet.
- **Search Results**

  If a thumbnail exists for an original application file, it can be used as a preview in the search results. You can display the thumbnail by choosing
  **Display Preview**.
