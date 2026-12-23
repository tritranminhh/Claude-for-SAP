# Display Converted Documents
Source: https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/1317b7d3a93c4763a041b49532666fd7/343cd2dcbe844947ad96de5f22706180.html?locale=en-US&version=2025.001

## Use

You use this process to display the documents converted by SAP 3D Visual Enterprise Generator.
You can display the converted files from standard SAP GUI in SAP 3D Visual
Enterprise Viewer or in a side panel for SAP GUI in SAP Business Client, or in the
**Visualize Document Info Record** app. Viewable files can be
added as an additional original to a document and can be displayed on the PLM Web UI
and SAP GUI.

## Prerequisites

You have installed the following:

- SAP 3D Visual Enterprise Generator
- SAP Business Client 3.5 or higher

## Process

### Display Converted Documents in DMS

You make the settings in Customizing for **Define Workstation
Application** under **Cross-Application
Components** -> **Document Management**
-> **General Data**.

For a selected workstation application type, under **Define the
workstation application in network** option, enter the application
path and program name as follows:

- `%auto%`: If you have specified SAP 3D Visual
  Enterprise Viewer as the default display tool.
- Enter the path to the SAP 3D Visual Enterprise Generator where the.exe
  file is available.

### Display Converted Documents in SAP Business Client

Two Collaborative Human Interface Parts (CHIPs) are provided to view the
converted documents in the side panel for SAP GUI in SAP Business Client.

The thumbnail CHIPs enable you to view the following:

- Converted file as a thumbnail
- Converted file in the SAP 3D Visual Enterprise Viewer

You implement the Business Add-In (BAdI) **BAdI: Get Files for Thumbnail
and Viewer Display** under **Cross-Application
Components** -> **Document Management**
-> **Visual Enterprise Generator** to obtain the types of
files that can be displayed as a thumbnail and viewer. If there is no
implementation provided, the system takes the first file in the document as the
viewable file.

From the thumbnail view, you can choose to see the 3D file in the viewer in a
separate window. The side panel of this application contains the Business
Context Viewer (BCV) data that displays the visual analytics for the selected
part based on the tagged business data.

### Display Converted Documents with Visual Enablement

You can view CAD data with the Visualize Document Info Record app. It embeds
viewing with respect to documents and visualizes files that are associated with
a document (VDS files, for example). If the Customizing for Visual Enablement is
set to **SAP PLM Visualization**, the app shows a 3D model
from BTP.

For information on how to use and customize visual enablement, see [Visualize Document Info Record](173-visualize-document-info-record.md "This app allows users with the Bill of Material (BOM) Engineer role to show 3D representations of specific product configurations based on a document info record (DIR). You can display DIR visualizations generated using the Visual Enterprise Generator or the Visualization SaaS application, and you can highlight corresponding parts in the visualization by selecting components in the Scene Tree table or directly in the 3D image.") and [Selection of Conversion Engine](363-selection-of-conversion-engine.md "Conversion engines are used to create 3D models either from VDS files in the Visual Enterprise Generator or from BTP.").

You adjust the settings in Customizing for **Visual
Enablement** under **Logistics** → **General** → **Document Management**. See also [Backend Configuration and Logging for Visual Enablement](176-backend-configuration-and-logging-for-visual-enablement.md "You can select the conversion engine you want to use for the 3D visualization of document info record data in the backend Customizing.").
