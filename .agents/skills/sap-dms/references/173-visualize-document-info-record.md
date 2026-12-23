# Visualize Document Info Record
Source: https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/1317b7d3a93c4763a041b49532666fd7/afb21a7deb8447eabe5d8f37246f2dfc.html?locale=en-US&version=2025.001

This app allows users with the Bill of Material (BOM) Engineer role to show 3D
representations of specific product configurations based on a document info record (DIR).
You can display DIR visualizations generated using the Visual Enterprise Generator or the
Visualization SaaS application, and you can highlight corresponding parts in the
visualization by selecting components in the Scene Tree table or directly in the 3D
image.

**Fiori ID:** F7803

## Prerequisites

- You must be assigned to the BOM Engineer role
  (**SAP\_BR\_BOM\_ENGINEER**) to access this app.
- The SAP Content Server is running (see also [Frontend Configuration for Visual Enablement](178-frontend-configuration-for-visual-enablement.md "If you want to use the Visualization SaaS application for SAP Integrated Product Development (BTP cloud solution) for the 3D visualization of document info record data, you need to carry out the configuration steps described here.")).

## Key Features

You can use this app to:

- Display DIR visualizations that have been generated using the Visual Enterprise
  Generator.
- Display DIR visualizations that have been generated using the Visualization SaaS application
  for `SAP Integrated Product
  Development`.
- Highlight a part in a visualization by selecting its corresponding component in the scene
  tree table.
- Highlight a component in a visualization by selecting it in the scene tree table.
- Hide or show components in the visualization.

> **Note**
>
> You need to set the DIR parameters (type, number, part, version) in the source app before you
> generate the visualization. You cannot change these parameters directly in the
> visualization app.

Receive notification whether a file has uploaded successfully by using the [BAdI: Processing Result of 3D Generation](177-badi-processing-result-of-3d-generation.md).

**Navigation**

- In SAP S/4HANA, you can navigate to this app from the **Manage
  Documents** app using the **Related
  Apps** function. Likewise, from the [Display Document](100-display-document.md) and [Change Document](92-change-document.md) apps.
- In SAP Engineering Control Center for SAP S/4HANA, you can set up a connection to visual
  enablement via instance-based navigation. For more information, see
  [Frontend Configuration for Visual Enablement](178-frontend-configuration-for-visual-enablement.md "If you want to use the Visualization SaaS application for SAP Integrated Product Development (BTP cloud solution) for the 3D visualization of document info record data, you need to carry out the configuration steps described here.").

## Relevant Business Catalog

SAP\_PLM\_BC\_DIR\_DISPLAY

## Supported Device Types

- Desktop
- Tablet
