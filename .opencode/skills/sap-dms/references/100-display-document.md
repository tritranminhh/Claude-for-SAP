# Display Document
Source: https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/1317b7d3a93c4763a041b49532666fd7/3bc8e452c021ee2de10000000a423f68.html?locale=en-US&version=2025.001

## Use

You can use this function to display a document and any original application files that belong to it by entering the document number and document type.

If you do not know the document number, you can use the search function (see [Search Functions](183-search-functions.md)).

> **Note**
>
> The processing functions for documents are also available in the browser in the context menu of a document (see [Document Browser on SAP GUI](07-document-browser-on-sap-gui.md) or [Document Browser on the Web UI](19-document-browser-on-the-web-ui.md)).
> You can also display thumbnails in the master record of a document (see [Thumbnails (SAP GUI)](108-thumbnails-sap-gui.md)).

## Prerequisites

Before you can display a document info record and any original application files that belong to it, the system carries out comprehensive checks.

- These include checks for the following authorizations:

  - Display document (transaction `CV03N)`
  - Display application data
  - Display application from archive
  - Display archive

  **See:** [Authorization Objects for Documents](25-authorization-objects-for-documents.md)

Before you can display the original application files, certain technical requirements must be met. You must make certain system settings before you can start an application or display an original application file. You make these settings in Customizing for **Cross-Application Components** under **Document Management** → **General Data**.

You can visualize document info records using the **Visualize Document Info
Record** app under **Menu** → **Environment** → **3D Visual Enterprise**. See also [Visualize Document Info Record](173-visualize-document-info-record.md "This app allows users with the Bill of Material (BOM) Engineer role to show 3D representations of specific product configurations based on a document info record (DIR). You can display DIR visualizations generated using the Visual Enterprise Generator or the Visualization SaaS application, and you can highlight corresponding parts in the visualization by selecting components in the Scene Tree table or directly in the 3D image.").
