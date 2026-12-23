# Displaying an Original Application File with SAP 3D Visual Enterprise Viewer
Source: https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/1317b7d3a93c4763a041b49532666fd7/c2a4b0516bd95905e10000000a44538d.html?locale=en-US&version=2025.001

## Use

You can display original application files with the integrated viewer in supported processing situations (for example, from the product structure or from the document info record).

**See also:**[SAP 3D Visual Enterprise Viewer for Displaying Original Application Files](179-sap-3d-visual-enterprise-viewer-for-displaying-original-appl.md)

## Prerequisites

You have made the settings in Customizing for **Document Management**for the viewer in the SAP system.

You are in a processing situation in which the display of original application files in the integrated viewer is supported.

**See also:** [SAP 3D Visual Enterprise Viewer for Displaying Original Application Files](179-sap-3d-visual-enterprise-viewer-for-displaying-original-appl.md)

## Procedure

You can display the original application file by clicking on the button (Display Original) or using the context menu (entry Display).

**Displaying Original Application Files from the Document Info Record**

1. Display the document info record.

   All existing original application files are listed on the tab page **Document Data** or **Originals**.
2. Position your cursor on the line of the original application file you want to display. Double-click on the original application file to start the viewer.

## Result

The system checks the settings in Customizing for **Document Management**for the current frontend type (such as PC with operating system Microsoft Windows NT). The system determines which viewer is appropriate for displaying the selected file format (for example \*.ACD format for AutoCAD files calls a 2D viewer).

The viewer is started automatically and displays the data of the original application file in a new screen section.

The following example shows the redlining feature in addition to the viewer.
