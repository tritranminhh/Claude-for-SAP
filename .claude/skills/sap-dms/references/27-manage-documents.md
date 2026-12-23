# Manage Documents
Source: https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/1317b7d3a93c4763a041b49532666fd7/1bc746147317485ca9a0847be2d0668b.html?locale=en-US&version=2025.001

With this app, you can manage document info records (DIR) and original application files. The term DIR refers to the master record of the
document. The DIR contains the actual document (or original application file) and the metadata about the document. You can search for
and view the documents based on filter criteria such as status, document number, document type, document version, document part, user,
and document description. Also, this app is draft compatible; hence, it allows you to keep unsaved changes if an editing activity is
interrupted and resume your editing later.

## Key Features

- Draft Enablement:

  Drafts are saved automatically in the background whenever you add or change information within a business entity (auto-save). This adds
  features like data-loss prevention, start-now continue-later, device-switch, locking mechanism, and collaborative editing.
- Search Document

  You can search for a document using filter criteria such as document number,
  document type, document version, document part, document description, user,
  and status. You can also search using a fuzzy search in the criteria.
- Create Document

  You can create a document that stores all the data required to process and manage a document (original application file). Information related
  to document data, originals, object links, descriptions and general information (document number, type, part) can be entered.

  > **Note**
  >
  > The document type can be configured to restrict the upload of files to one main file for a DIR. This can be done by setting the
  > **One Main File per Document** flag as `True` in Customizing under **Cross-Application Components** → **Document Management** → **Control Data** → **Define DMS Document Types**. If this configuration is maintained for the document type, you must upload a single file for a DIR. If
  > you upload more than one file, the system saves the attachments, but displays a warning message that you are
  > recommended to upload a single file for a DIR.
  > Please note that this configuration is applicable only for the `Manage Documents` app and the Attachments reuse component in
  > SAP Fiori. For more information, see [Flavors of UI Consumption](https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/1317b7d3a93c4763a041b49532666fd7/65c053d50b434e119e462a76c218dbdf.html?locale=en-US&version=2025.001) under Attachment Service.
  > It does not apply to the SAP GUI document transactions or BAPIs in the backend.
- Create a New Version

  You can select a document from the list view and create a new document version.
- Copying a Document

  You can create a new document by copying from an existing document if the following prerequisites apply:

  - The document that you want to use as a template for copying must already exist.
  - The document that you copy from must have the same document type as the one you want to create.
- Edit Document

  You can edit a document by opening the document from the list view in edit mode and making changes.
- Display Document

  You can view document details such as document data, originals, object links, document versions, descriptions, and general information by
  clicking on a document in the list view.
- Download Originals

  You can download the original application files associated with a document from the list view.
- Navigation to Visualization of Document Info Records

  You can navigate to the [Visualize Document Info Record](173-visualize-document-info-record.md "This app allows users with the Bill of Material (BOM) Engineer role to show 3D representations of specific product configurations based on a document info record (DIR). You can display DIR visualizations generated using the Visual Enterprise Generator or the Visualization SaaS application, and you can highlight corresponding parts in the visualization by selecting components in the Scene Tree table or directly in the 3D image.")
  app through the **Related Apps** function.
- Classification

  The classification system allows you to use characteristics to describe
  documents according to criteria that you define, and to group similar
  documents together in classes.

  Integration with the classification system provides the following document
  search options:

  - You can define extra fields for the basic data screen.
  - You can assign keywords to a document.
- Object Links:

  You can link documents to the following SAP objects in order to document the objects in more detail for various business
  processes:
  - Material
  - Document info record
  - Equipment
  - Functional location
  - Customer
  - Vendor/Supplier
  - Inspection Lot
  - Maintenance Notification
  - Quality Notification
  - Measuring Points

  In some scenarios, a leading business object may set a deletion flag to ensure that the object link to a DIR cannot be deleted.
  In this case, an information icon is displayed next to the object link to indicate that it is locked from deletion. You cannot
  delete this object link. However, if the leading business object subsequently disables this deletion flag, the information
  icon is no longer displayed and the object link can now be deleted if required.
- Change Number

  Engineering Change Management in SAP is a process given to change various aspects of
  production Basic Data (For example: BOMs, Task Lists, Materials and
  Documents) with history. Similarly, in the Manage Document app, you can use
  the Change Number field to change various aspects of documents.

  The change number is stored in the basic data within the document info
  record. It is important to note that you can only process a document with
  reference to a single change number at a time. Once you save the change
  number in the document info record, it becomes permanent and cannot be
  modified.

  For more information, see [Engineering Change Management (LO-ECH)](https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/1317b7d3a93c4763a041b49532666fd7/da6cb953495bb44ce10000000a174cb4.html?locale=en-US&version=2025.001) and [Engineering Change Management on the Web User Interface (UI)](https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/1317b7d3a93c4763a041b49532666fd7/4d53ea16cba94bca895005a97f074e37.html?locale=en-US&version=2025.001).
- Access Control Management

  Access control management (ACM) provides a robust framework for
  administering access authorizations through access control contexts (ACCs).
  You can use access control management (ACM) to administer access
  authorizations granted by access control contexts (ACCs), ensuring that
  users have appropriate permissions for different documents. For more
  information, refer to [Access Control Management (ACM)](https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/1317b7d3a93c4763a041b49532666fd7/7002016b884443b1b02f5f6a3c4eb714.html?locale=en-US&version=2025.001).

## Limitations

- The following fields are not available on the User Interface:

  - Superior Document
- Currently, you can add object links only for the following business objects: Document Info
  Record (`DRAW`), Material Master
  (`MARA`), Equipment
  (`EQUI`), and Functional Location
  (`IFLOT`), Customer
  (`KNA1`), Vendor/Supplier
  (`LFA1`), Inspection Lot
  (`QALS`), Maintenance
  Notification (`PMQMEL`), Quality
  Notification (`QMQMEL`), Measuring
  Points (`IMPTT`).
- In the list view of the `Manage Documents` app, the option to download the originals for one or more documents is currently not
  supported in iOS and MacOS devices.

## Supported Device Types

- Desktop
- Tablet
- Smartphone

## Relevant Business Catalog

- `SAP\_PLM\_BC\_DIR\_DISPLAY`

## Prerequisites

You must be assigned to the following roles to access this app:

- Design Engineer
  (`SAP\_BR\_DESIGN\_ENGINEER`)
- Document Handling
  (`SAP\_BCR\_PLM\_DIR\_PC`)

**Maintain Storage Category**

To configure repositories for holding documents, perform the customizing activity in SPRO under **Cross-Application Components** → **Document Management** → **Additional Settings – Simplification** → **Attachment Service – Storage Repository Activation**. For `SAP S/4HANA`, maintaining a default storage category is a
prerequisite for Attachment Service.

Customers in `SAP S/4HANA` can derive the storage category based on the user
details, document type, and file type. This can be done by implementing the BAdI
`DOCUMENT\_STORAGE01`, method `BEFORE\_CHECKIN`. This
BAdI can be invoked from Attachment Service at the time of uploading the attachment, that is, before the check-in operation.

For information about Attachment Service, under **Product Assistance**, see **Cross Components** → **SAP Enterprise Content Management** → **Attachment Service**.

> **Note**
>
> Also, for the defined Document Type in the customizing activity in SPRO under **Cross-Application Components** → **Document Management** → **Control Data** → **Define DMS Document Types**, ensure that the **Use KPro** flag is selected.
