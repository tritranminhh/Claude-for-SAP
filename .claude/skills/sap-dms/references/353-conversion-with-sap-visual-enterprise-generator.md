# Conversion with SAP Visual Enterprise Generator
Source: https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/1317b7d3a93c4763a041b49532666fd7/f7da2c500a18407990faa404fd0bb5e1.html?locale=en-US&version=2025.001

## Use

You use this component for conversion of original Computer Aided Design (CAD) files into various file formats such as.RH,.JPG, and so on, and 3D visualization through the SAP 3D Visual Enterprise Viewer.

You send documents from Document Management (DM) to the SAP 3D Visual Enterprise Generator for conversion. SAP 3D Visual Enterprise Generator returns the converted documents to DM storage. These documents contain a metadata identifier that links the converted document and SAP business data.

You can display the models from the documents through the SAP 3D Visual Enterprise Viewer. Metadata identifiers tagged to the models enable the business application to display the associated viewables from DM in the side panel in the form of thumbnail and 3D viewer.

In the viewer application, the Business Context viewer (BCV) side panel displays the graphical data elements and their configured business context. This enables you to understand the use of the element in different SAP applications.

## Implementation Considerations

SAP Conversion Server is not required for the process.

## Integration

Communication between DM and SAP 3D Visual Enterprise Generator is through web services.

## Features

Integration of DM with SAP 3D Visual Enterprise Generator enables you to:

- Convert 2D and 3D CAD originals to lightweight 2D and 3D viewable formats. You can also convert into various other formats such as.JPG,.JT,.GIF, and so on. You can also add tags to the business data.
- Display converted documents in DM using SAP 3D Visual Enterprise Viewer or SAP 3D Visual Enterprise Author. The metadata identifier associated with the files enables you to display the relevant graphical and text data for the converted document.
