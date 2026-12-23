# Functions and Structure of Document on the Web UI
Source: https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/1317b7d3a93c4763a041b49532666fd7/a77ad852eaf8aa1ae10000000a44538d.html?locale=en-US&version=2025.001

## Use

When you create, change, or display a document on the PLM Web UI (see [Editing Documents on the PLM Web UI](10-editing-documents-on-the-web-ui.md)), the system provides the information and functions described below.

A document consists of a document info record (DIR) and one or more original application files that you assign to the DIR. For more information about the relationship between the DIR and the original application file, see [Document Info Records and Original Application Files](03-document-info-records-and-original-application-files.md).

## Features

**Document**

The current activity (for example, create, change, or display) and the document number are shown at the top of the screen.

**Basic Functions and Menus**

The basic functions and menus are constantly embedded in the document screen and can be accessed at any time. You can use the following menus:

- **Additional Functions**

  In the standard system, the **Additional Functions** menu provides functions such as **Add to Favorites**. When you execute this function from an existing document, the system adds the document to the favorites menu in the PLM Web UI work center. You can also add more additional functions by using enhancement concepts.
- **You can also**

  In the **You can also** menu, you can switch to different PLM Web UI functions and objects directly. For example, you can use the following options:

  - **Display Document**
  - **Display in Object Navigator**
  - **Change Document**
  - **Open Document Browser**
  - **Create Document**
  - **Copy Document**

In addition to the menus, you can use the following pushbuttons:

- **Save**
- **Refresh**
- **Edit** or **Read Only**
- **Check Entries**

Some of the functions and menus are context sensitive, that is, their availability depends on the activity that you are currently performing. For example, when you process a document in display mode, the **Edit** pushbutton is available, provided you have the required authorization.

**Document Header**

The document header identifies the document by providing the document type, part, version, and description.

**Document Tab Pages**

When you open a document on the PLM Web UI, all information from the document info record is structured using the following tab pages:

- [General Data](12-general-data.md)
- [Descriptions](13-descriptions.md)
- [Status](14-status.md)
- [Object Links](15-object-links.md)
- [Classes](16-classes-and-characteristic-values.md)
- [Characteristic Values](16-classes-and-characteristic-values.md)
- [Originals Processing](17-originals-processing.md)
- [Authorizations](18-authorizations.md)
- [Process Route](https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/1317b7d3a93c4763a041b49532666fd7/d23ac343630a4b3a888435cc496b1af4.html?locale=en-US&version=2025.001)

The functions provided on the tab pages include the following:

- Describing a document (also in multiple languages)
- Processing a document
- Linking to different SAP objects (for example, material master)
- Classifying a document
- Processing originals
- Processing authorizations
