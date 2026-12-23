# Displaying Original Application Files
Source: https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/1317b7d3a93c4763a041b49532666fd7/bc61e9522806b267e10000000a441470.html?locale=en-US&version=2025.001

## Prerequisites

**Customizing Settings for Document Management**

Under
**General Data** you must make the following settings:

| Data that is necessary | Activity in Customizing |
| --- | --- |
| You set the **Workstation application** can be started from the document info record for display. | Set the start authorization for the workstation application under **General data** → **Define workstation application.** |
| You set which workstation application, dependent on the frontend computer is to be started for **displaying** and from which directory the program is called. | Set the path for the program call for the application type 1 (display) under **General data** → **Define workstation application** → **Define workstation application in network.** |
| The system creates a temporary copy for the following processing situations:   - DM on the SAP GUI: To display an original application file that is located in   [Secure Storage Areas](134-storage-in-secure-areas-of-document-management.md) - DM on the PLM Web UI: To display an original application file that is located on the content server | To display these original application file, set the file format that you want the system to create under **General Data** → **Define workstation application**. |
| You can also use the integrated viewer to display the original application files.  For more information, see the following:   - [Viewer for Displaying Original Application Files on SAP GUI](167-viewer-for-displaying-original-application-files-on-sap-gui.md) - [Viewer for Displaying Original Application Files on PLM Web UI](141-viewer-for-displaying-original-application-files-on-plm-web.md) | You must first enter the required data under **General Settings** → **Define workstation application** in order to use the integrated viewer.   - Maintain all data on the detail screen that are supported for processing original application files with the workstation application such as for the application   **Direct Model** for processing JT files. - Set which viewer you want to use to display the original application files for the workstation application (for example, Direct Model). Work step:   **Maintain workstation application in network**. |
| Digital mockup viewing allows 3D models to be displayed in the development phase.  For more information, see the following:   - [Digital Mock-Up Viewing](165-digital-mock-up-viewing.md) (SAP GUI) - [Digital Mockup Viewing (PLM Web UI)](170-digital-mockup-viewing-plm-web-ui.md) | You must make the settings in Customizing for **Document Management** before you can display a 3D model of an assembly and its components in the Engineering Workbench.  For more information, see the following:   - [Setting up Customizing for DMU Viewing](166-setting-up-customizing-for-dmu-viewing.md) (SAP GUI) - [Customizing for DMU Viewing (PLM Web UI)](171-customizing-for-dmu-viewing-plm-web-ui.md) |

**Processing a Document Info Record**

To display original application files, you must first process the document info record that belongs to the original application file.

You have the necessary
[authorizations](25-authorization-objects-for-documents.md).

## Context

You can display the original application files while you are processing a document. The procedures for displaying original application files are the same regardless of where they are stored. Additional settings, however, must be made in Customizing to display the files from a secure storage area.

## Procedure

1. Process the document info record in create, change, or display mode.
2. Navigate to the
   **Originals** tab page on the SAP GUI, or to the
   **Originals Processing** tab page on the PLM Web UI.
3. You have the following options for displaying original application files:
   - Double-click the original application file. This starts the application for displaying the original application file.
   - Select the entry and choose
     on the SAP GUI or the
     **Display** pushbutton on the PLM Web UI.

## Results

The system opens the original in a second window using the relevant workstation application. The check-in icon does not change because the original is only displayed.

You can use all active functions of the application. You can also still process the document info record or close it while processing the original application file in the application.
