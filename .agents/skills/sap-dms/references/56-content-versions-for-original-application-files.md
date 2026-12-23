# Content Versions for Original Application Files
Source: https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/1317b7d3a93c4763a041b49532666fd7/f775bd5210544a4ee10000000a423f68.html?locale=en-US&version=2025.001

## Use

Certain processing statuses of an original application file (for example, file 1 and file 4) are of special importance to the person who created it or other employees and must be available at a later point. You must be able to reproduce these special processing statuses - distinguished by the different statuses of the document info record - without constantly creating new versions.

For this reason, it is useful to save several, chosen processing statuses
**automatically** for
**one** version in a secure area. These automatically saved process statuses are called content versions. You can display them at any time.

## Integration

In Customizing for
**Document Management,** you define statuses for the document types by choosing
**Control Data** → **Define Document Types** → **Define Document Statuses**. Set the
**Content version for originals** indicator.

## Prerequisites

- The original application file is stored in a secure area.

  For document management on the SAP GUI, storage can have occurred in one of the following secure areas:

  - If storage using the Knowledge Provider is set for the document type, the original application file must be located in one of the defined storage categories (for example SAP database, HTTP content server).
  - If storage using the Knowledge Provider is not set for the document type, the original application file must be located in one of the following data carriers: SAP Database, vault or archive.

  For document management on the PLM Web UI, the Knowledge Provider is set for the document type and the original application file is located in one of the defined storage categories (for example, HTTP content server).
- The workstation application is defined in Customizing so that the original model supports content versions. The settings are made under
  **General Data** → **Define Workstation Application**.

## Features

Important processing statuses of original application files are saved in a secure area. These processing statuses are often the basis for further processing. It could happen that later version contain incorrect information or are technically incorrect. In this case, the original application file that was saved in a secure area is still available.

Use the status to control that a copy is automatically created for further processing of original application files that are in secure areas and are to be processed later. This control is done using status indicator
**Content versions for originals** that you can set in the definition of a status.

The new processing base or copy is a content version (also called
“audit” in earlier Releases).

## Activities

The system creates content versions automatically.

You can display content versions in the document info record on the
**Originals** tab page on the SAP GUI, or on the
**Originals Processing** tab page on the PLM Web UI. From there, you can select a content version for further processing.
