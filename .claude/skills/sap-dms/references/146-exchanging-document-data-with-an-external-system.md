# Exchanging Document Data with an External System
Source: https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/1317b7d3a93c4763a041b49532666fd7/5fa5ea52e25fb267e10000000a441470.html?locale=en-US&version=2025.001

## Use

> **Note**
>
> This topic is relevant only for document management (DM) on the SAP GUI. It is not relevant for DM on the PLM Web UI.

The
**Insert** function allows you to transfer document data between document management and an external system (for example, CAD system).

> **Note**
>
> **Example**
> You are editing a technical drawing (for example, a design drawing for a driving gear) in a CAD system. You want to insert a gearwheel in this drawing. Your document management system contains a document with an original application file that is a drawing of this gearwheel.

## Features

If you are working with the CAD dialog RFC interface, an RFC link is established between an external system and the SAP GUI (graphical user interface). This connection allows you to access SAP transactions and transfer data.

The Insert function allows you to transfer the following document data between document management and an external system:

- Document key data (
  **document**,
  **document type**,
  **document part**,
  **version**)
- Access path for original application file

## Activities

1. In edit mode in the external system, choose the function for displaying a document.

   The
   **Display Document: Initial Screen** appears.
2. Enter your document data.

   The
   **Display Document: Basic Data** screen appears.
3. Highlight the original application file that you want to insert.
4. Choose
   **Original** → **Insert**.

   The original application file for the gearwheel is inserted in the design drawing for the driving gear.

   In the status bar of the document you see the following information:

   **Document
   <Document number>
   <Document type>
   <Document part>
   <Version> has been inserted.**

**Hints on Finding a Document Using Object Links:**

In the external system, you are searching for a material (the gearwheel) via classes.

- You find the material master record.

  The material is linked to a document that has an original application file for the gearwheel.
- To display documents that are linked to a material, choose
  **Extras** → **Document data**.

  You see the
  **Linked Documents** dialog box with a list of all documents that are linked to the material.
- Select a field of the document whose original application file you want to copy to the CAD system.
- Choose
  **Insert original**.

  If more than one original application file has been entered for the document, you can choose one.
