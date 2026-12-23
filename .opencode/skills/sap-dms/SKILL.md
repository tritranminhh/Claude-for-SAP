---
name: sap-dms
description: |
  SAP Document Management (CA-DMS) full-detail reference for S/4HANA 2025 FPS01. Covers the
  document info record (DIR, table DRAW/DRAT/DRAD) and its original application files on both
  SAP GUI (transactions CV01N/CV02N/CV03N/CV04N create/change/display/find a DIR, CVW3/CVW4
  web-based document search and maintenance services) and the PLM Web UI / Fiori apps (Manage
  Documents, Visualize Document Info Record — Fiori ID F7803). Covers object links (material,
  equipment, customer, product, BOM, change record), classification (classes/characteristics),
  version management, content server / SAP Knowledge Provider (KPro) storage, the Document Info
  Record Service API OData service (API_DMS_PROCESS_SRV, entities A_DocumentInfoRecord /
  A_DocInfoRecdObjLinkProduct / etc.), the CV development-class BAdIs and customer exits
  (DOCUMENT_AUTH01, DOCUMENT_MAIN01, DOCUMENT_STATUS01, DOCUMENT_STORAGE01, DOCUMENT_FILES01,
  DOCUMENT_MAN02, DOCUMENT_NUMBER01, DOCUMENT_PROC01, DOCUMENT_WEB01, DOCUMENT_OFFINTEGR01,
  exits SAPLCVV2/SAPLCVV5), and integration with SAP Document Management Service (Application
  Option), SAP Intelligent Product Design, and SAP Integrated Product Development.
  Reads raw section files for complete procedural accuracy.
license: proprietary
metadata:
  version: "1.0.0"
  last_verified: "2026-09-21"
  s4hana_release: "S/4HANA 2025 FPS01"
  component: "CA-DMS"
  doc_version: "2025.001"
  source: "https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/1317b7d3a93c4763a041b49532666fd7/428ee752dc60287ee10000000a44176d.html?version=2025.001"
  source_dir: ".claude/skills/sap-dms/references"
  topic_count: 410
  image_count: 24
---

# SAP Document Management (CA-DMS) — Full Reference

## CRITICAL INSTRUCTION

**For any specific procedure, step-by-step detail, or configuration setting: READ the section file directly using the Read tool.**
Do NOT rely on training memory — the section files at the path below are the authoritative source.

```
Base path: .claude/skills/sap-dms/references/
```

Diagrams referenced from the section files live in `.claude/skills/sap-dms/references/images/` and are linked inline as `![diagram](images/...)`.

When the user asks about a topic, identify the correct section file(s) from the index below and READ them before answering.

---

## Quick Answers

Facts asked often enough that a file read shouldn't be needed. For anything beyond this table,
read the referenced section file.

| Question | Answer |
|---|---|
| What SAP component is this? | CA-DMS (Cross-Application Document Management System), development class `CV`. |
| Create / change / display / find a DIR on SAP GUI — which transactions? | `CV01N` create, `CV02N` change, `CV03N` display, `CV04N` find. See `83-creating-a-document-sap-gui.md`, `93-changing-documents-sap-gui.md`. |
| Core master data object of DMS? | The Document Info Record (DIR) — table `DRAW` (header), `DRAT` (text), `DRAD` (object links). |
| Fiori apps for DMS? | **Manage Documents** (manage DIRs and originals, draft-enabled — `27-manage-documents.md`); **Visualize Document Info Record**, Fiori ID `F7803` (`173-visualize-document-info-record.md`). |
| REST/OData API for DIRs? | `API_DMS_PROCESS_SRV` ("Document Info Record Service API"), metadata at `/sap/opu/odata/SAP/API_DMS_PROCESS_SRV/$metadata`, entity `A_DocumentInfoRecord` (+ description/object-link/classification child entities). See `403-document-info-record-service-api.md`. |
| Where are the DMS BAdIs documented? | `237-enhancements-using-business-add-ins-document.md` — `DOCUMENT_AUTH01` (authorization), `DOCUMENT_FILES01` (original files), `DOCUMENT_MAIN01` (general processing), `DOCUMENT_STATUS01` (status checks), `DOCUMENT_STORAGE01` (original-file transport), plus undocumented `DOCUMENT_MAN02`, `DOCUMENT_NUMBER01`, `DOCUMENT_PROC01`, `DOCUMENT_WEB01`, `DOCUMENT_OFFINTEGR01`. |
| What is a DIR's original file stored via? | The content server / SAP Knowledge Provider (KPro), configured as a storage system + storage category in Customizing. See `04-processing-options.md`, `381-configuration-settings-for-document-management-dms.md`. |
| What can a DIR link to? | Material, equipment, customer, product (via API), bill of material, change record — "object links." See `407-`–`409-*-object-links.md`. |
| Difference between SAP GUI DMS and PLM Web UI DMS? | Some functions exist only on one side; see `05-document-management-on-sap-gui-and-plm-web-ui.md` and SAP Notes 1819440 / 1946629 referenced there. |
| DMS integration with SAP Intelligent Product Design / Integrated Product Development? | See `383`–`394-*.md` (Intelligent Product Design) and `393`–`402-*.md` (Integrated Product Development). |

---

## Topic → Section File Index

### Document Management

| Topic | Section File(s) |
|-------|----------------|
| Document Management | `01-document-management.md` (4KB) |

### Examples of the Uses of Document Management

| Topic | Section File(s) |
|-------|----------------|
| Examples of the Uses of Document Management | `02-examples-of-the-uses-of-document-management.md` (2KB) |

### Document Info Records and Original Application Files

| Topic | Section File(s) |
|-------|----------------|
| Document Info Records and Original Application Files | `03-document-info-records-and-original-application-files.md` (1KB) |

### Processing Options

| Topic | Section File(s) |
|-------|----------------|
| Processing Options | `04-processing-options.md` (1KB) |

### Document Management on SAP GUI and PLM Web UI

| Topic | Section File(s) |
|-------|----------------|
| Document Management on SAP GUI and PLM Web UI | `05-document-management-on-sap-gui-and-plm-web-ui.md` (2KB) |
| &nbsp;&nbsp;Document Management Menu on SAP GUI | `06-document-management-menu-on-sap-gui.md` (2KB) |
| &nbsp;&nbsp;Document Browser on SAP GUI | `07-document-browser-on-sap-gui.md` (4KB) |
| &nbsp;&nbsp;Document on the Web UI | `08-document-on-the-web-ui.md` (3KB) |
| &nbsp;&nbsp;&nbsp;&nbsp;Document Processing on the Web UI | `09-document-processing-on-the-web-ui.md` (2KB) |
| &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Editing Documents on the Web UI | `10-editing-documents-on-the-web-ui.md` (3KB) |
| &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Functions and Structure of Document on the Web UI | `11-functions-and-structure-of-document-on-the-web-ui.md` (3KB) |
| &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;General Data | `12-general-data.md` (5KB) |
| &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Descriptions | `13-descriptions.md` (1KB) |
| &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Status | `14-status.md` (4KB) |
| &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Object Links | `15-object-links.md` (1KB) |
| &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Classes and Characteristic Values | `16-classes-and-characteristic-values.md` (1KB) |
| &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Originals Processing | `17-originals-processing.md` (6KB) |
| &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Authorizations | `18-authorizations.md` (1KB) |
| &nbsp;&nbsp;Document Browser on the Web UI | `19-document-browser-on-the-web-ui.md` (7KB) |
| &nbsp;&nbsp;&nbsp;&nbsp;Navigation Area in Document Browser | `20-navigation-area-in-document-browser.md` (6KB) |
| &nbsp;&nbsp;&nbsp;&nbsp;Content Area in Document Browser | `21-content-area-in-document-browser.md` (6KB) |
| &nbsp;&nbsp;&nbsp;&nbsp;Document Browser Folders (Document Structures) | `22-document-browser-folders-document-structures.md` (2KB) |
| &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Creating Subfolders | `23-creating-subfolders.md` (1KB) |
| &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Creating Documents | `24-creating-documents.md` (1KB) |

### Authorization Objects for Documents

| Topic | Section File(s) |
|-------|----------------|
| Authorization Objects for Documents | `25-authorization-objects-for-documents.md` (6KB) |
| &nbsp;&nbsp;Access Control Management | `26-access-control-management.md` (0KB) |

### Manage Documents

| Topic | Section File(s) |
|-------|----------------|
| Manage Documents | `27-manage-documents.md` (9KB) |

### Document Info Record

| Topic | Section File(s) |
|-------|----------------|
| Document Info Record | `28-document-info-record.md` (2KB) |

### Document Number

| Topic | Section File(s) |
|-------|----------------|
| Document Number | `29-document-number.md` (2KB) |
| &nbsp;&nbsp;Internal Number Assignment | `30-internal-number-assignment.md` (1KB) |
| &nbsp;&nbsp;Mixed Number Assignment | `31-mixed-number-assignment.md` (2KB) |

### Document Type

| Topic | Section File(s) |
|-------|----------------|
| Document Type | `32-document-type.md` (2KB) |

### Document Part

| Topic | Section File(s) |
|-------|----------------|
| Document Part | `33-document-part.md` (1KB) |
| &nbsp;&nbsp;List of Document Parts (SAP GUI) | `34-list-of-document-parts-sap-gui.md` (1KB) |
| &nbsp;&nbsp;List of Document Parts (PLM Web UI) | `35-list-of-document-parts-plm-web-ui.md` (1KB) |

### Document Version

| Topic | Section File(s) |
|-------|----------------|
| Document Version | `36-document-version.md` (3KB) |
| &nbsp;&nbsp;Version List (SAP GUI) | `37-version-list-sap-gui.md` (1KB) |
| &nbsp;&nbsp;Version List (PLM Web UI) | `38-version-list-plm-web-ui.md` (1KB) |

### Default Settings

| Topic | Section File(s) |
|-------|----------------|
| Default Settings | `39-default-settings.md` (1KB) |
| &nbsp;&nbsp;Default Settings (SAP GUI) | `40-default-settings-sap-gui.md` (1KB) |
| &nbsp;&nbsp;Default Settings (PLM Web UI) | `41-default-settings-plm-web-ui.md` (1KB) |

### Document Description

| Topic | Section File(s) |
|-------|----------------|
| Document Description | `42-document-description.md` (2KB) |
| &nbsp;&nbsp;Creating Descriptions (SAP GUI) | `43-creating-descriptions-sap-gui.md` (1KB) |
| &nbsp;&nbsp;Creating Descriptions (PLM Web UI) | `44-creating-descriptions-plm-web-ui.md` (2KB) |
| &nbsp;&nbsp;Copying Text | `45-copying-text.md` (2KB) |

### Definition of Responsibility

| Topic | Section File(s) |
|-------|----------------|
| Definition of Responsibility | `46-definition-of-responsibility.md` (2KB) |
| &nbsp;&nbsp;Defining the Persons Responsible for a Document | `47-defining-the-persons-responsible-for-a-document.md` (1KB) |

### Saving Documents

| Topic | Section File(s) |
|-------|----------------|
| Saving Documents | `48-saving-documents.md` (1KB) |

### Status Management

| Topic | Section File(s) |
|-------|----------------|
| Status Management | `49-status-management.md` (3KB) |
| &nbsp;&nbsp;Defining Statuses | `50-defining-statuses.md` (2KB) |
| &nbsp;&nbsp;Definition of a Status Network | `51-definition-of-a-status-network.md` (2KB) |
| &nbsp;&nbsp;&nbsp;&nbsp;Displaying the Status Network | `52-displaying-the-status-network.md` (3KB) |
| &nbsp;&nbsp;Status History | `53-status-history.md` (3KB) |
| &nbsp;&nbsp;Release Status of Documents | `54-release-status-of-documents.md` (3KB) |
| &nbsp;&nbsp;Complete for Engineering Change Management | `55-complete-for-engineering-change-management.md` (3KB) |
| &nbsp;&nbsp;Content Versions for Original Application Files | `56-content-versions-for-original-application-files.md` (3KB) |
| &nbsp;&nbsp;Storing Original Application Files | `57-storing-original-application-files.md` (3KB) |
| &nbsp;&nbsp;Overview of Additional Functions after Status Changes | `58-overview-of-additional-functions-after-status-changes.md` (2KB) |
| &nbsp;&nbsp;Maintaining the Document Status (SAP GUI) | `59-maintaining-the-document-status-sap-gui.md` (2KB) |
| &nbsp;&nbsp;Maintaining the Document Status (PLM Web UI) | `60-maintaining-the-document-status-plm-web-ui.md` (2KB) |

### Linking Objects to a Document

| Topic | Section File(s) |
|-------|----------------|
| Linking Objects to a Document | `61-linking-objects-to-a-document.md` (4KB) |
| &nbsp;&nbsp;Linking Documents to SAP Objects (SAP GUI) | `62-linking-documents-to-sap-objects-sap-gui.md` (2KB) |
| &nbsp;&nbsp;Linking Documents to SAP Objects (PLM Web UI) | `63-linking-documents-to-sap-objects-plm-web-ui.md` (2KB) |
| &nbsp;&nbsp;Displaying Object Links | `64-displaying-object-links.md` (2KB) |
| &nbsp;&nbsp;Adding Other Objects | `65-adding-other-objects.md` (1KB) |
| &nbsp;&nbsp;Additional Functions for Object Links on SAP GUI | `66-additional-functions-for-object-links-on-sap-gui.md` (2KB) |
| &nbsp;&nbsp;&nbsp;&nbsp;Creating Long Texts for Object Links | `67-creating-long-texts-for-object-links.md` (1KB) |
| &nbsp;&nbsp;&nbsp;&nbsp;Additional Objects for Object Links | `68-additional-objects-for-object-links.md` (3KB) |
| &nbsp;&nbsp;&nbsp;&nbsp;Classifying Object Links | `69-classifying-object-links.md` (2KB) |
| &nbsp;&nbsp;Creating Long Texts for Object Links on PLM Web UI | `70-creating-long-texts-for-object-links-on-plm-web-ui.md` (1KB) |

### Creation of a Simple Document Hierarchy

| Topic | Section File(s) |
|-------|----------------|
| Creation of a Simple Document Hierarchy | `71-creation-of-a-simple-document-hierarchy.md` (1KB) |
| &nbsp;&nbsp;Defining a Superior Document | `72-defining-a-superior-document.md` (1KB) |
| &nbsp;&nbsp;Displaying a Document Hierarchy | `73-displaying-a-document-hierarchy.md` (2KB) |
| &nbsp;&nbsp;Displaying a Document Hierarchy Graphic | `74-displaying-a-document-hierarchy-graphic.md` (1KB) |

### Approval Using Digital Signatures

| Topic | Section File(s) |
|-------|----------------|
| Approval Using Digital Signatures | `75-approval-using-digital-signatures.md` (6KB) |
| &nbsp;&nbsp;Setting a Digital Signature for a Document | `76-setting-a-digital-signature-for-a-document.md` (2KB) |
| &nbsp;&nbsp;Executing Digital Signatures: Signature Processes with Signature Strategies | `77-executing-digital-signatures-signature-processes-with-signat.md` (5KB) |
| &nbsp;&nbsp;Finding a Document with a Digital Signature | `78-finding-a-document-with-a-digital-signature.md` (1KB) |
| &nbsp;&nbsp;Monitoring and Logging of Signature Processes | `79-monitoring-and-logging-of-signature-processes.md` (1KB) |
| &nbsp;&nbsp;Analyzing Logs for Digital Signatures | `80-analyzing-logs-for-digital-signatures.md` (4KB) |

### Create Document

| Topic | Section File(s) |
|-------|----------------|
| Create Document | `81-create-document.md` (3KB) |

### Before Creating a Document Info Record

| Topic | Section File(s) |
|-------|----------------|
| Before Creating a Document Info Record | `82-before-creating-a-document-info-record.md` (1KB) |

### Creating a Document (SAP GUI)

| Topic | Section File(s) |
|-------|----------------|
| Creating a Document (SAP GUI) | `83-creating-a-document-sap-gui.md` (1KB) |

### Creating a Document (PLM Web UI)

| Topic | Section File(s) |
|-------|----------------|
| Creating a Document (PLM Web UI) | `84-creating-a-document-plm-web-ui.md` (1KB) |

### Copying a Document (SAP GUI)

| Topic | Section File(s) |
|-------|----------------|
| Copying a Document (SAP GUI) | `85-copying-a-document-sap-gui.md` (2KB) |
| &nbsp;&nbsp;Displaying the Sequence of Source Documents | `86-displaying-the-sequence-of-source-documents.md` (1KB) |

### Copying a Document (PLM Web UI)

| Topic | Section File(s) |
|-------|----------------|
| Copying a Document (PLM Web UI) | `87-copying-a-document-plm-web-ui.md` (2KB) |

### Creating a New Version

| Topic | Section File(s) |
|-------|----------------|
| Creating a New Version | `88-creating-a-new-version.md` (3KB) |
| &nbsp;&nbsp;Creating New Versions from the Initial Screen (SAP GUI) | `89-creating-new-versions-from-the-initial-screen-sap-gui.md` (2KB) |
| &nbsp;&nbsp;Creating New Versions from the Initial Screen (PLM Web UI) | `90-creating-new-versions-from-the-initial-screen-plm-web-ui.md` (2KB) |
| &nbsp;&nbsp;Creating New Versions During Document Processing (SAP GUI) | `91-creating-new-versions-during-document-processing-sap-gui.md` (2KB) |

### Change Document

| Topic | Section File(s) |
|-------|----------------|
| Change Document | `92-change-document.md` (2KB) |

### Changing Documents (SAP GUI)

| Topic | Section File(s) |
|-------|----------------|
| Changing Documents (SAP GUI) | `93-changing-documents-sap-gui.md` (1KB) |
| &nbsp;&nbsp;Changing a Document Using the Change Function | `94-changing-a-document-using-the-change-function.md` (2KB) |
| &nbsp;&nbsp;Changing a Document from Display Mode | `95-changing-a-document-from-display-mode.md` (0KB) |
| &nbsp;&nbsp;Changing Documents from the Hierarchy | `96-changing-documents-from-the-hierarchy.md` (1KB) |
| &nbsp;&nbsp;Changing the Deletion Indicator | `97-changing-the-deletion-indicator.md` (2KB) |

### Changing Documents (PLM Web UI)

| Topic | Section File(s) |
|-------|----------------|
| Changing Documents (PLM Web UI) | `98-changing-documents-plm-web-ui.md` (1KB) |

### Marking Documents for Deletion (PLM Web UI)

| Topic | Section File(s) |
|-------|----------------|
| Marking Documents for Deletion (PLM Web UI) | `99-marking-documents-for-deletion-plm-web-ui.md` (1KB) |

### Display Document

| Topic | Section File(s) |
|-------|----------------|
| Display Document | `100-display-document.md` (2KB) |

### Displaying Documents (SAP GUI)

| Topic | Section File(s) |
|-------|----------------|
| Displaying Documents (SAP GUI) | `101-displaying-documents-sap-gui.md` (2KB) |

### Displaying Documents (PLM Web UI)

| Topic | Section File(s) |
|-------|----------------|
| Displaying Documents (PLM Web UI) | `102-displaying-documents-plm-web-ui.md` (1KB) |

### Displaying a Long Text

| Topic | Section File(s) |
|-------|----------------|
| Displaying a Long Text | `103-displaying-a-long-text.md` (1KB) |

### Displaying Document Parts and Versions (SAP GUI)

| Topic | Section File(s) |
|-------|----------------|
| Displaying Document Parts and Versions (SAP GUI) | `104-displaying-document-parts-and-versions-sap-gui.md` (2KB) |

### Displaying Document Parts and Versions (PLM Web UI)

| Topic | Section File(s) |
|-------|----------------|
| Displaying Document Parts and Versions (PLM Web UI) | `105-displaying-document-parts-and-versions-plm-web-ui.md` (1KB) |

### Displaying Output

| Topic | Section File(s) |
|-------|----------------|
| Displaying Output | `106-displaying-output.md` (1KB) |

### Displaying Change Documents

| Topic | Section File(s) |
|-------|----------------|
| Displaying Change Documents | `107-displaying-change-documents.md` (1KB) |

### Thumbnails (SAP GUI)

| Topic | Section File(s) |
|-------|----------------|
| Thumbnails (SAP GUI) | `108-thumbnails-sap-gui.md` (1KB) |

### Thumbnails (PLM Web UI)

| Topic | Section File(s) |
|-------|----------------|
| Thumbnails (PLM Web UI) | `109-thumbnails-plm-web-ui.md` (2KB) |

### Original Application File of a Document Info Record

| Topic | Section File(s) |
|-------|----------------|
| Original Application File of a Document Info Record | `110-original-application-file-of-a-document-info-record.md` (6KB) |

### Creating Content Versions

| Topic | Section File(s) |
|-------|----------------|
| Creating Content Versions | `111-creating-content-versions.md` (3KB) |
| &nbsp;&nbsp;Creating Content Versions Automatically | `112-creating-content-versions-automatically.md` (2KB) |
| &nbsp;&nbsp;Creating Content Versions Manually | `113-creating-content-versions-manually.md` (3KB) |
| &nbsp;&nbsp;Activating Content Versions (PLM Web UI) | `114-activating-content-versions-plm-web-ui.md` (1KB) |

### Creating Additional Files (SAP GUI)

| Topic | Section File(s) |
|-------|----------------|
| Creating Additional Files (SAP GUI) | `115-creating-additional-files-sap-gui.md` (3KB) |

### Adding Files to an Original (PLM Web UI)

| Topic | Section File(s) |
|-------|----------------|
| Adding Files to an Original (PLM Web UI) | `116-adding-files-to-an-original-plm-web-ui.md` (1KB) |

### Workstation Application for Processing Originals

| Topic | Section File(s) |
|-------|----------------|
| Workstation Application for Processing Originals | `117-workstation-application-for-processing-originals.md` (6KB) |
| &nbsp;&nbsp;Desktop Office Integration | `118-desktop-office-integration.md` (6KB) |
| &nbsp;&nbsp;&nbsp;&nbsp;Link-Server Technology | `119-link-server-technology.md` (2KB) |
| &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Processing Originals (Microsoft Office Integration) | `120-processing-originals-microsoft-office-integration.md` (5KB) |
| &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Creating Links for SAP Fields | `121-creating-links-for-sap-fields.md` (4KB) |
| &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Updating Field Contents | `122-updating-field-contents.md` (1KB) |
| &nbsp;&nbsp;&nbsp;&nbsp;File-Property Technology | `123-file-property-technology.md` (5KB) |
| &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Transferring File Properties (FORM_INF) | `124-transferring-file-properties-form-inf.md` (3KB) |
| &nbsp;&nbsp;&nbsp;&nbsp;List of SAP Fields | `125-list-of-sap-fields.md` (3KB) |

### Preparing a Data Carrier

| Topic | Section File(s) |
|-------|----------------|
| Preparing a Data Carrier | `126-preparing-a-data-carrier.md` (4KB) |

### Maintaining Data for the Original Application File (SAP GUI)

| Topic | Section File(s) |
|-------|----------------|
| Maintaining Data for the Original Application File (SAP GUI) | `127-maintaining-data-for-the-original-application-file-sap-gui.md` (2KB) |

### Maintaining Data for the Original Application File (PLM Web UI)

| Topic | Section File(s) |
|-------|----------------|
| Maintaining Data for the Original Application File (PLM Web UI) | `128-maintaining-data-for-the-original-application-file-plm-web-u.md` (2KB) |
| &nbsp;&nbsp;Adding Originals | `129-adding-originals.md` (2KB) |
| &nbsp;&nbsp;Creating Originals | `130-creating-originals.md` (2KB) |
| &nbsp;&nbsp;Storage of Data in Storage Systems Using the Knowledge Provider | `131-storage-of-data-in-storage-systems-using-the-knowledge-provi.md` (4KB) |
| &nbsp;&nbsp;&nbsp;&nbsp;Checking In Originals (PLM Web UI) | `132-checking-in-originals-plm-web-ui.md` (3KB) |
| &nbsp;&nbsp;&nbsp;&nbsp;Using the Check-In As Function (PLM Web UI) | `133-using-the-check-in-as-function-plm-web-ui.md` (1KB) |
| &nbsp;&nbsp;Storage in Secure Areas of Document Management | `134-storage-in-secure-areas-of-document-management.md` (4KB) |
| &nbsp;&nbsp;&nbsp;&nbsp;Checking an Original Application File into the SAP Database | `135-checking-an-original-application-file-into-the-sap-database.md` (3KB) |
| &nbsp;&nbsp;&nbsp;&nbsp;Checking an Original Application File into an Archive | `136-checking-an-original-application-file-into-an-archive.md` (3KB) |
| &nbsp;&nbsp;&nbsp;&nbsp;Checking an Original Application File into a Vault | `137-checking-an-original-application-file-into-a-vault.md` (4KB) |

### Source Files (Templates) for Original Application Files

| Topic | Section File(s) |
|-------|----------------|
| Source Files (Templates) for Original Application Files | `138-source-files-templates-for-original-application-files.md` (2KB) |

### Displaying Original Application Files

| Topic | Section File(s) |
|-------|----------------|
| Displaying Original Application Files | `139-displaying-original-application-files.md` (5KB) |
| &nbsp;&nbsp;Displaying Original Application Files from the Document List | `140-displaying-original-application-files-from-the-document-list.md` (2KB) |

### Viewer for Displaying Original Application Files on PLM Web UI

| Topic | Section File(s) |
|-------|----------------|
| Viewer for Displaying Original Application Files on PLM Web UI | `141-viewer-for-displaying-original-application-files-on-plm-web.md` (4KB) |

### Processing an Original Application File

| Topic | Section File(s) |
|-------|----------------|
| Processing an Original Application File | `142-processing-an-original-application-file.md` (6KB) |
| &nbsp;&nbsp;Processing an Original Application File in a Secure Storage Area | `143-processing-an-original-application-file-in-a-secure-storage.md` (4KB) |
| &nbsp;&nbsp;Resetting the Storage Data of Originals (SAP GUI) | `144-resetting-the-storage-data-of-originals-sap-gui.md` (3KB) |
| &nbsp;&nbsp;Resetting the Storage Data of Originals (PLM Web UI) | `145-resetting-the-storage-data-of-originals-plm-web-ui.md` (2KB) |

### Exchanging Document Data with an External System

| Topic | Section File(s) |
|-------|----------------|
| Exchanging Document Data with an External System | `146-exchanging-document-data-with-an-external-system.md` (3KB) |

### Default Values for Original Application Files

| Topic | Section File(s) |
|-------|----------------|
| Default Values for Original Application Files | `147-default-values-for-original-application-files.md` (1KB) |

### Optical Archiving

| Topic | Section File(s) |
|-------|----------------|
| Optical Archiving | `148-optical-archiving.md` (1KB) |

### Conversion

| Topic | Section File(s) |
|-------|----------------|
| Conversion | `149-conversion.md` (1KB) |
| &nbsp;&nbsp;Conversion (SAP GUI) | `150-conversion-sap-gui.md` (7KB) |
| &nbsp;&nbsp;&nbsp;&nbsp;Installing the Converter | `151-installing-the-converter.md` (5KB) |
| &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Hints on the Communication Programs | `152-hints-on-the-communication-programs.md` (4KB) |
| &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Connecting the Converter | `153-connecting-the-converter.md` (13KB) |
| &nbsp;&nbsp;&nbsp;&nbsp;Customizing for Conversions | `154-customizing-for-conversions.md` (3KB) |
| &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Maintaining Customizing for Conversions | `155-maintaining-customizing-for-conversions.md` (3KB) |
| &nbsp;&nbsp;&nbsp;&nbsp;Converting Documents (Automatic Start) | `156-converting-documents-automatic-start.md` (2KB) |
| &nbsp;&nbsp;&nbsp;&nbsp;Converting Documents (Manual Start) | `157-converting-documents-manual-start.md` (2KB) |
| &nbsp;&nbsp;&nbsp;&nbsp;Converting Assemblies | `158-converting-assemblies.md` (3KB) |
| &nbsp;&nbsp;&nbsp;&nbsp;Displaying Messages | `159-displaying-messages.md` (2KB) |
| &nbsp;&nbsp;&nbsp;&nbsp;Administrative Utilities | `160-administrative-utilities.md` (2KB) |
| &nbsp;&nbsp;&nbsp;&nbsp;Setting up an RFC Destination for a RFC Server | `161-setting-up-an-rfc-destination-for-a-rfc-server.md` (2KB) |
| &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Setting Up the Program Start Using Gateway | `162-setting-up-the-program-start-using-gateway.md` (4KB) |
| &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Setting up Registration on the Gateway | `163-setting-up-registration-on-the-gateway.md` (3KB) |
| &nbsp;&nbsp;&nbsp;&nbsp;Example Installation of a Conversion Server | `164-example-installation-of-a-conversion-server.md` (4KB) |
| &nbsp;&nbsp;&nbsp;&nbsp;Digital Mock-Up Viewing | `165-digital-mock-up-viewing.md` (6KB) |
| &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Setting up Customizing for DMU Viewing | `166-setting-up-customizing-for-dmu-viewing.md` (3KB) |
| &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Viewer for Displaying Original Application Files on SAP GUI | `167-viewer-for-displaying-original-application-files-on-sap-gui.md` (8KB) |
| &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Displaying 3D Models of Assemblies | `168-displaying-3d-models-of-assemblies.md` (3KB) |
| &nbsp;&nbsp;Conversion (PLM Web UI) | `169-conversion-plm-web-ui.md` (2KB) |
| &nbsp;&nbsp;&nbsp;&nbsp;Digital Mockup Viewing (PLM Web UI) | `170-digital-mockup-viewing-plm-web-ui.md` (5KB) |
| &nbsp;&nbsp;&nbsp;&nbsp;Customizing for DMU Viewing (PLM Web UI) | `171-customizing-for-dmu-viewing-plm-web-ui.md` (2KB) |
| &nbsp;&nbsp;&nbsp;&nbsp;Integration of Viewer for DMU Viewing (PLM Web UI) | `172-integration-of-viewer-for-dmu-viewing-plm-web-ui.md` (6KB) |

### Visualize Document Info Record

| Topic | Section File(s) |
|-------|----------------|
| Visualize Document Info Record | `173-visualize-document-info-record.md` (3KB) |

### Implementation and Configuration Information

| Topic | Section File(s) |
|-------|----------------|
| Implementation and Configuration Information | `174-implementation-and-configuration-information.md` (1KB) |
| &nbsp;&nbsp;Implement SAP Fiori Apps | `175-implement-sap-fiori-apps.md` (5KB) |
| &nbsp;&nbsp;Backend Configuration and Logging for Visual Enablement | `176-backend-configuration-and-logging-for-visual-enablement.md` (4KB) |
| &nbsp;&nbsp;BAdI: Processing Result of 3D Generation | `177-badi-processing-result-of-3d-generation.md` (1KB) |
| &nbsp;&nbsp;Frontend Configuration for Visual Enablement | `178-frontend-configuration-for-visual-enablement.md` (18KB) |

### SAP 3D Visual Enterprise Viewer for Displaying Original Application Files

| Topic | Section File(s) |
|-------|----------------|
| SAP 3D Visual Enterprise Viewer for Displaying Original Application Files | `179-sap-3d-visual-enterprise-viewer-for-displaying-original-appl.md` (6KB) |

### Displaying an Original Application File with SAP 3D Visual Enterprise Viewer

| Topic | Section File(s) |
|-------|----------------|
| Displaying an Original Application File with SAP 3D Visual Enterprise Viewer | `180-displaying-an-original-application-file-with-sap-3d-visual-e.md` (2KB) |

### Redlining for Original Application Files

| Topic | Section File(s) |
|-------|----------------|
| Redlining for Original Application Files | `181-redlining-for-original-application-files.md` (5KB) |
| &nbsp;&nbsp;Maintain Conversation | `182-maintain-conversation.md` (5KB) |

### Search Functions

| Topic | Section File(s) |
|-------|----------------|
| Search Functions | `183-search-functions.md` (1KB) |

### Search Functions (SAP GUI)

| Topic | Section File(s) |
|-------|----------------|
| Search Functions (SAP GUI) | `184-search-functions-sap-gui.md` (2KB) |
| &nbsp;&nbsp;Graphic: Options for Finding a Document | `185-graphic-options-for-finding-a-document.md` (0KB) |
| &nbsp;&nbsp;The Process of Finding Documents | `186-the-process-of-finding-documents.md` (2KB) |
| &nbsp;&nbsp;&nbsp;&nbsp;Finding Documents Using Document Data | `187-finding-documents-using-document-data.md` (4KB) |
| &nbsp;&nbsp;&nbsp;&nbsp;Finding Documents Using Classification | `188-finding-documents-using-classification.md` (2KB) |
| &nbsp;&nbsp;&nbsp;&nbsp;Finding Documents Using Linked Objects | `189-finding-documents-using-linked-objects.md` (2KB) |
| &nbsp;&nbsp;&nbsp;&nbsp;Finding a Document via Text Elements | `190-finding-a-document-via-text-elements.md` (2KB) |
| &nbsp;&nbsp;&nbsp;&nbsp;Resetting or Deleting Search Data | `191-resetting-or-deleting-search-data.md` (1KB) |
| &nbsp;&nbsp;Definition of Selection Variants | `192-definition-of-selection-variants.md` (3KB) |
| &nbsp;&nbsp;Full Text Search for Original Application Files | `193-full-text-search-for-original-application-files.md` (3KB) |
| &nbsp;&nbsp;Evaluation and Processing of the Document List | `194-evaluation-and-processing-of-the-document-list.md` (2KB) |
| &nbsp;&nbsp;&nbsp;&nbsp;Determining Contents of Document Lists | `195-determining-contents-of-document-lists.md` (4KB) |
| &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Save Layout | `196-save-layout.md` (2KB) |
| &nbsp;&nbsp;&nbsp;&nbsp;Displaying Additional Data | `197-displaying-additional-data.md` (2KB) |
| &nbsp;&nbsp;&nbsp;&nbsp;Keeping a Document List | `198-keeping-a-document-list.md` (2KB) |
| &nbsp;&nbsp;&nbsp;&nbsp;Processing Documents from Document Lists | `199-processing-documents-from-document-lists.md` (2KB) |
| &nbsp;&nbsp;&nbsp;&nbsp;Integrating Enterprise-Specific Processes | `200-integrating-enterprise-specific-processes.md` (3KB) |
| &nbsp;&nbsp;&nbsp;&nbsp;Processing Document from the Worklists | `201-processing-document-from-the-worklists.md` (2KB) |
| &nbsp;&nbsp;Find Documents in the World Wide Web | `202-find-documents-in-the-world-wide-web.md` (6KB) |
| &nbsp;&nbsp;&nbsp;&nbsp;Searching for Documents in the Web | `203-searching-for-documents-in-the-web.md` (1KB) |
| &nbsp;&nbsp;Enhanced Document Search | `204-enhanced-document-search.md` (3KB) |

### Search Functions (PLM Web UI)

| Topic | Section File(s) |
|-------|----------------|
| Search Functions (PLM Web UI) | `205-search-functions-plm-web-ui.md` (2KB) |
| &nbsp;&nbsp;Process of Finding Documents | `206-process-of-finding-documents.md` (3KB) |
| &nbsp;&nbsp;&nbsp;&nbsp;Finding Documents Using Document Data | `207-finding-documents-using-document-data.md` (3KB) |
| &nbsp;&nbsp;&nbsp;&nbsp;Finding Documents Using Classification | `208-finding-documents-using-classification.md` (2KB) |
| &nbsp;&nbsp;&nbsp;&nbsp;Finding Documents Using Linked Objects | `209-finding-documents-using-linked-objects.md` (1KB) |
| &nbsp;&nbsp;&nbsp;&nbsp;Finding Documents Using Full Text Search | `210-finding-documents-using-full-text-search.md` (1KB) |
| &nbsp;&nbsp;&nbsp;&nbsp;Full Text Search for Original Application Files | `211-full-text-search-for-original-application-files.md` (2KB) |
| &nbsp;&nbsp;Defining Search Queries | `212-defining-search-queries.md` (2KB) |
| &nbsp;&nbsp;Evaluation and Processing of the Search Results | `213-evaluation-and-processing-of-the-search-results.md` (2KB) |

### Document Search

| Topic | Section File(s) |
|-------|----------------|
| Document Search | `214-document-search.md` (3KB) |

### Document Structures

| Topic | Section File(s) |
|-------|----------------|
| Document Structures | `215-document-structures.md` (3KB) |

### Multiple Use of Documents

| Topic | Section File(s) |
|-------|----------------|
| Multiple Use of Documents | `216-multiple-use-of-documents.md` (1KB) |

### Maintenance Functions for Document Structures

| Topic | Section File(s) |
|-------|----------------|
| Maintenance Functions for Document Structures | `217-maintenance-functions-for-document-structures.md` (1KB) |
| &nbsp;&nbsp;Exploding Document Structures | `218-exploding-document-structures.md` (3KB) |
| &nbsp;&nbsp;Where-Used List for Documents | `219-where-used-list-for-documents.md` (5KB) |

### Variant Document Structure as a BOM Group

| Topic | Section File(s) |
|-------|----------------|
| Variant Document Structure as a BOM Group | `220-variant-document-structure-as-a-bom-group.md` (4KB) |
| &nbsp;&nbsp;Changing a BOM Group (Variant Document Structure) | `221-changing-a-bom-group-variant-document-structure.md` (3KB) |
| &nbsp;&nbsp;Displaying a BOM Group (Variant Document Structure) | `222-displaying-a-bom-group-variant-document-structure.md` (2KB) |

### Enhancements to the SAP System in the Area of PLM

| Topic | Section File(s) |
|-------|----------------|
| Enhancements to the SAP System in the Area of PLM | `223-enhancements-to-the-sap-system-in-the-area-of-plm.md` (5KB) |

### Enhancements in Document Management

| Topic | Section File(s) |
|-------|----------------|
| Enhancements in Document Management | `224-enhancements-in-document-management.md` (2KB) |
| &nbsp;&nbsp;Enhancements using Customer Exits (Document) | `225-enhancements-using-customer-exits-document.md` (3KB) |
| &nbsp;&nbsp;&nbsp;&nbsp;Saving Recipient Lists (EXIT_SAPLCVV1_001) | `226-saving-recipient-lists-exit-saplcvv1-001.md` (1KB) |
| &nbsp;&nbsp;&nbsp;&nbsp;Screen: Basic Data for Maintaining Documents | `227-screen-basic-data-for-maintaining-documents.md` (1KB) |
| &nbsp;&nbsp;&nbsp;&nbsp;Screen: Recipient Lists (EXIT_SAPLCVV1_002) | `228-screen-recipient-lists-exit-saplcvv1-002.md` (2KB) |
| &nbsp;&nbsp;&nbsp;&nbsp;Determine Original Application File (EXIT_SAPLCVV1_003) | `229-determine-original-application-file-exit-saplcvv1-003.md` (2KB) |
| &nbsp;&nbsp;&nbsp;&nbsp;Document Part and Version (EXIT_SAPLCVV1_004) | `230-document-part-and-version-exit-saplcvv1-004.md` (1KB) |
| &nbsp;&nbsp;&nbsp;&nbsp;Create Distribution Order (EXIT_SAPLCVV2_001) | `231-create-distribution-order-exit-saplcvv2-001.md` (2KB) |
| &nbsp;&nbsp;&nbsp;&nbsp;Check Part Order (EXIT_SAPLCVV2_002) | `232-check-part-order-exit-saplcvv2-002.md` (1KB) |
| &nbsp;&nbsp;&nbsp;&nbsp;Create Initial Order (EXIT_SAPLCVV2_003) | `233-create-initial-order-exit-saplcvv2-003.md` (1KB) |
| &nbsp;&nbsp;&nbsp;&nbsp;Determine Context (EXIT_SAPLCVV5_001) | `234-determine-context-exit-saplcvv5-001.md` (2KB) |
| &nbsp;&nbsp;&nbsp;&nbsp;ITS Access (EXIT_SAPLCVVW_001) | `235-its-access-exit-saplcvvw-001.md` (1KB) |
| &nbsp;&nbsp;&nbsp;&nbsp;Determining the Application (EXIT_SAPLCVV1_005) | `236-determining-the-application-exit-saplcvv1-005.md` (0KB) |
| &nbsp;&nbsp;Enhancements Using Business Add-Ins (Document) | `237-enhancements-using-business-add-ins-document.md` (2KB) |
| &nbsp;&nbsp;&nbsp;&nbsp;Enhancement Without Modification of the Object Links | `238-enhancement-without-modification-of-the-object-links.md` (4KB) |
| &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Screen Container and Customer-Specific Subscreen | `239-screen-container-and-customer-specific-subscreen.md` (2KB) |
| &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Subscreens for Processing of Link Data | `240-subscreens-for-processing-of-link-data.md` (6KB) |
| &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Subscreens for Document Search (Using Link Data) | `241-subscreens-for-document-search-using-link-data.md` (4KB) |
| &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Reading and Transferring PBO Data | `242-reading-and-transferring-pbo-data.md` (2KB) |
| &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Writing and Transferring PAI Data | `243-writing-and-transferring-pai-data.md` (2KB) |
| &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Implementation Interface | `244-implementation-interface.md` (4KB) |
| &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Determining Whether an Object Exists | `245-determining-whether-an-object-exists.md` (1KB) |
| &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Checks when Setting Deletion Flag for Document | `246-checks-when-setting-deletion-flag-for-document.md` (1KB) |
| &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Example: Connection of an Object and Implementation | `247-example-connection-of-an-object-and-implementation.md` (2KB) |
| &nbsp;&nbsp;&nbsp;&nbsp;Checking Authorization from the Document Management Systems | `248-checking-authorization-from-the-document-management-systems.md` (1KB) |
| &nbsp;&nbsp;&nbsp;&nbsp;Processing of Original Application Files | `249-processing-of-original-application-files.md` (2KB) |
| &nbsp;&nbsp;&nbsp;&nbsp;General Document Processing | `250-general-document-processing.md` (2KB) |
| &nbsp;&nbsp;&nbsp;&nbsp;General Document Processing (II) | `251-general-document-processing-ii.md` (2KB) |
| &nbsp;&nbsp;&nbsp;&nbsp;Status checks | `252-status-checks.md` (1KB) |
| &nbsp;&nbsp;&nbsp;&nbsp;Transport of Original Application Files | `253-transport-of-original-application-files.md` (2KB) |
| &nbsp;&nbsp;&nbsp;&nbsp;Checking the Attributes of the Document Key | `254-checking-the-attributes-of-the-document-key.md` (2KB) |
| &nbsp;&nbsp;&nbsp;&nbsp;Filter for DMS processes | `255-filter-for-dms-processes.md` (1KB) |
| &nbsp;&nbsp;&nbsp;&nbsp;Enhancements for Internet Scenarios | `256-enhancements-for-internet-scenarios.md` (1KB) |
| &nbsp;&nbsp;&nbsp;&nbsp;Enhancements for Microsoft Office integration | `257-enhancements-for-microsoft-office-integration.md` (2KB) |
| &nbsp;&nbsp;&nbsp;&nbsp;Displaying Original Application Files with the Viewer | `258-displaying-original-application-files-with-the-viewer.md` (2KB) |
| &nbsp;&nbsp;Enhancements Using User Exits (Document) | `259-enhancements-using-user-exits-document.md` (2KB) |

### Enhancements Using Customer Exits (Material Master)

| Topic | Section File(s) |
|-------|----------------|
| Enhancements Using Customer Exits (Material Master) | `260-enhancements-using-customer-exits-material-master.md` (4KB) |

### Enhancements in the Area Engineering Change Management

| Topic | Section File(s) |
|-------|----------------|
| Enhancements in the Area Engineering Change Management | `261-enhancements-in-the-area-engineering-change-management.md` (2KB) |

### Enhancements in BOMs

| Topic | Section File(s) |
|-------|----------------|
| Enhancements in BOMs | `262-enhancements-in-boms.md` (1KB) |
| &nbsp;&nbsp;Enhancements Using Customer Exits (BOMs) | `263-enhancements-using-customer-exits-boms.md` (3KB) |
| &nbsp;&nbsp;Enhancements using Business Transaction Events (BOMs) | `264-enhancements-using-business-transaction-events-boms.md` (2KB) |
| &nbsp;&nbsp;&nbsp;&nbsp;Update of a BOM (CS000010) | `265-update-of-a-bom-cs000010.md` (1KB) |

### Enhancements in the Classification System

| Topic | Section File(s) |
|-------|----------------|
| Enhancements in the Classification System | `266-enhancements-in-the-classification-system.md` (2KB) |

### Enhancements in Variant Configuration

| Topic | Section File(s) |
|-------|----------------|
| Enhancements in Variant Configuration | `267-enhancements-in-variant-configuration.md` (6KB) |

### Classification for Document Management

| Topic | Section File(s) |
|-------|----------------|
| Classification for Document Management | `268-classification-for-document-management.md` (1KB) |

### Before you Classify a Document

| Topic | Section File(s) |
|-------|----------------|
| Before you Classify a Document | `269-before-you-classify-a-document.md` (2KB) |

### Classifying Documents (SAP GUI)

| Topic | Section File(s) |
|-------|----------------|
| Classifying Documents (SAP GUI) | `270-classifying-documents-sap-gui.md` (1KB) |
| &nbsp;&nbsp;Classifying a Document in the Document Info Record | `271-classifying-a-document-in-the-document-info-record.md` (2KB) |
| &nbsp;&nbsp;Classifying Documents in the Classification System | `272-classifying-documents-in-the-classification-system.md` (2KB) |
| &nbsp;&nbsp;Changing the Classification Data of a Document | `273-changing-the-classification-data-of-a-document.md` (1KB) |
| &nbsp;&nbsp;Additional Data for a Document | `274-additional-data-for-a-document.md` (2KB) |

### Classifying Documents (PLM Web UI)

| Topic | Section File(s) |
|-------|----------------|
| Classifying Documents (PLM Web UI) | `275-classifying-documents-plm-web-ui.md` (1KB) |
| &nbsp;&nbsp;Classifying a Document in the Document Info Record (PLM Web UI) | `276-classifying-a-document-in-the-document-info-record-plm-web-u.md` (3KB) |

### Engineering Change Management in Document Management

| Topic | Section File(s) |
|-------|----------------|
| Engineering Change Management in Document Management | `277-engineering-change-management-in-document-management.md` (4KB) |

### Creating a Change Master Record

| Topic | Section File(s) |
|-------|----------------|
| Creating a Change Master Record | `278-creating-a-change-master-record.md` (2KB) |

### Making Reservations in Engineering Change Management

| Topic | Section File(s) |
|-------|----------------|
| Making Reservations in Engineering Change Management | `279-making-reservations-in-engineering-change-management.md` (2KB) |
| &nbsp;&nbsp;Reserving a Document for a Change Number (SAP GUI) | `280-reserving-a-document-for-a-change-number-sap-gui.md` (2KB) |
| &nbsp;&nbsp;Reserving a Document for a Change Number (PLM Web UI) | `281-reserving-a-document-for-a-change-number-plm-web-ui.md` (1KB) |
| &nbsp;&nbsp;Processing a Reserved Document (SAP GUI) | `282-processing-a-reserved-document-sap-gui.md` (1KB) |
| &nbsp;&nbsp;Processing a Reserved Document (PLM Web UI) | `283-processing-a-reserved-document-plm-web-ui.md` (1KB) |

### Revision Level Assignment

| Topic | Section File(s) |
|-------|----------------|
| Revision Level Assignment | `284-revision-level-assignment.md` (3KB) |
| &nbsp;&nbsp;Assigning a Revision Level to a Document | `285-assigning-a-revision-level-to-a-document.md` (2KB) |
| &nbsp;&nbsp;Changing a Revision Level | `286-changing-a-revision-level.md` (2KB) |
| &nbsp;&nbsp;Displaying a Revision Level | `287-displaying-a-revision-level.md` (1KB) |

### Engineering Change Requests (ECRs)

| Topic | Section File(s) |
|-------|----------------|
| Engineering Change Requests (ECRs) | `288-engineering-change-requests-ecrs.md` (2KB) |
| &nbsp;&nbsp;Changing a Document with an ECR | `289-changing-a-document-with-an-ecr.md` (1KB) |
| &nbsp;&nbsp;Checking a Document and Converting an ECR | `290-checking-a-document-and-converting-an-ecr.md` (3KB) |
| &nbsp;&nbsp;Changing a Document and Completing an ECO | `291-changing-a-document-and-completing-an-eco.md` (2KB) |

### Document Distribution

| Topic | Section File(s) |
|-------|----------------|
| Document Distribution | `292-document-distribution.md` (2KB) |

### Recipient Management

| Topic | Section File(s) |
|-------|----------------|
| Recipient Management | `293-recipient-management.md` (1KB) |

### Recipients

| Topic | Section File(s) |
|-------|----------------|
| Recipients | `294-recipients.md` (3KB) |
| &nbsp;&nbsp;Creating a Recipient | `295-creating-a-recipient.md` (1KB) |

### Recipient Lists

| Topic | Section File(s) |
|-------|----------------|
| Recipient Lists | `296-recipient-lists.md` (4KB) |
| &nbsp;&nbsp;Create recipient list | `297-create-recipient-list.md` (3KB) |
| &nbsp;&nbsp;Copying Documents from the Product Structure | `298-copying-documents-from-the-product-structure.md` (1KB) |
| &nbsp;&nbsp;Selecting Original Application Files for Distribution | `299-selecting-original-application-files-for-distribution.md` (2KB) |
| &nbsp;&nbsp;Displaying the Recipient of a Document | `300-displaying-the-recipient-of-a-document.md` (4KB) |
| &nbsp;&nbsp;Displaying the Documents That a Recipient is Sent | `301-displaying-the-documents-that-a-recipient-is-sent.md` (2KB) |
| &nbsp;&nbsp;Defining a Context | `302-defining-a-context.md` (4KB) |
| &nbsp;&nbsp;Defining the Distribution Type | `303-defining-the-distribution-type.md` (5KB) |
| &nbsp;&nbsp;&nbsp;&nbsp;Distribution Type and Communication Type | `304-distribution-type-and-communication-type.md` (2KB) |
| &nbsp;&nbsp;&nbsp;&nbsp;List of Distribution Types in the Standard System | `305-list-of-distribution-types-in-the-standard-system.md` (6KB) |
| &nbsp;&nbsp;&nbsp;&nbsp;SAPscript Forms | `306-sapscript-forms.md` (3KB) |

### Distribution orders

| Topic | Section File(s) |
|-------|----------------|
| Distribution orders | `307-distribution-orders.md` (6KB) |
| &nbsp;&nbsp;Initial Order for Distribution | `308-initial-order-for-distribution.md` (2KB) |
| &nbsp;&nbsp;Part Order for Distribution | `309-part-order-for-distribution.md` (3KB) |
| &nbsp;&nbsp;Distribution Order Package | `310-distribution-order-package.md` (2KB) |
| &nbsp;&nbsp;Distribution Process | `311-distribution-process.md` (3KB) |
| &nbsp;&nbsp;Starting Document Distribution | `312-starting-document-distribution.md` (4KB) |
| &nbsp;&nbsp;Starting the Distribution for a Recipient List | `313-starting-the-distribution-for-a-recipient-list.md` (4KB) |
| &nbsp;&nbsp;Starting Distribution by an Event | `314-starting-distribution-by-an-event.md` (5KB) |
| &nbsp;&nbsp;Additional Data for Distribution Orders | `315-additional-data-for-distribution-orders.md` (2KB) |

### Distribution Log

| Topic | Section File(s) |
|-------|----------------|
| Distribution Log | `316-distribution-log.md` (2KB) |
| &nbsp;&nbsp;Displaying the Distribution Log | `317-displaying-the-distribution-log.md` (4KB) |
| &nbsp;&nbsp;Starting the Distribution from the Log | `318-starting-the-distribution-from-the-log.md` (4KB) |
| &nbsp;&nbsp;Confirming Output | `319-confirming-output.md` (2KB) |
| &nbsp;&nbsp;Confirming Receipt | `320-confirming-receipt.md` (2KB) |
| &nbsp;&nbsp;Ending a Part Order | `321-ending-a-part-order.md` (1KB) |

### Authorization Objects for Document Distribution

| Topic | Section File(s) |
|-------|----------------|
| Authorization Objects for Document Distribution | `322-authorization-objects-for-document-distribution.md` (2KB) |

### Product Structure Browser

| Topic | Section File(s) |
|-------|----------------|
| Product Structure Browser | `323-product-structure-browser.md` (6KB) |

### Product Structure Filters

| Topic | Section File(s) |
|-------|----------------|
| Product Structure Filters | `324-product-structure-filters.md` (3KB) |
| &nbsp;&nbsp;Defining General Filters | `325-defining-general-filters.md` (2KB) |
| &nbsp;&nbsp;Defining Private Filters | `326-defining-private-filters.md` (3KB) |
| &nbsp;&nbsp;Activating/Deactivating Filters | `327-activating-deactivating-filters.md` (1KB) |
| &nbsp;&nbsp;Checking Filters | `328-checking-filters.md` (2KB) |
| &nbsp;&nbsp;Using Additional Filters | `329-using-additional-filters.md` (3KB) |

### Settings for the Product Structure

| Topic | Section File(s) |
|-------|----------------|
| Settings for the Product Structure | `330-settings-for-the-product-structure.md` (3KB) |

### Displaying the Product Structure

| Topic | Section File(s) |
|-------|----------------|
| Displaying the Product Structure | `331-displaying-the-product-structure.md` (4KB) |
| &nbsp;&nbsp;Selecting Initial Object using Stack | `332-selecting-initial-object-using-stack.md` (2KB) |
| &nbsp;&nbsp;Entering Values for Parameter Effectivity | `333-entering-values-for-parameter-effectivity.md` (4KB) |
| &nbsp;&nbsp;Processing the Displayed Product Structure | `334-processing-the-displayed-product-structure.md` (2KB) |
| &nbsp;&nbsp;Displaying Dependencies using Context Menus | `335-displaying-dependencies-using-context-menus.md` (2KB) |

### Processing Objects of a Product Structure

| Topic | Section File(s) |
|-------|----------------|
| Processing Objects of a Product Structure | `336-processing-objects-of-a-product-structure.md` (4KB) |
| &nbsp;&nbsp;Copy Objects using Drag and Drop | `337-copy-objects-using-drag-and-drop.md` (2KB) |
| &nbsp;&nbsp;&nbsp;&nbsp;Copying Documents using Drag and Drop | `338-copying-documents-using-drag-and-drop.md` (2KB) |
| &nbsp;&nbsp;&nbsp;&nbsp;Copying Change Objects using Drag and Drop | `339-copying-change-objects-using-drag-and-drop.md` (4KB) |
| &nbsp;&nbsp;Maintaining Objects in the Engineering Workbench | `340-maintaining-objects-in-the-engineering-workbench.md` (2KB) |
| &nbsp;&nbsp;Maintaining Structures from Plant Maintenance | `341-maintaining-structures-from-plant-maintenance.md` (1KB) |
| &nbsp;&nbsp;&nbsp;&nbsp;Function Overview for Functional Locations | `342-function-overview-for-functional-locations.md` (3KB) |
| &nbsp;&nbsp;&nbsp;&nbsp;Function Overview for Equipment | `343-function-overview-for-equipment.md` (3KB) |

### Displaying an Original Application File with the Viewer

| Topic | Section File(s) |
|-------|----------------|
| Displaying an Original Application File with the Viewer | `344-displaying-an-original-application-file-with-the-viewer.md` (3KB) |

### Using the Product Structure for Object Folders

| Topic | Section File(s) |
|-------|----------------|
| Using the Product Structure for Object Folders | `345-using-the-product-structure-for-object-folders.md` (4KB) |
| &nbsp;&nbsp;Creating Object Folders | `346-creating-object-folders.md` (1KB) |
| &nbsp;&nbsp;Checking Objects from the Product Structure into a Folder | `347-checking-objects-from-the-product-structure-into-a-folder.md` (2KB) |
| &nbsp;&nbsp;Object Transfer in Folder Processing | `348-object-transfer-in-folder-processing.md` (3KB) |

### Displaying the Product Structure with the Simple List Display

| Topic | Section File(s) |
|-------|----------------|
| Displaying the Product Structure with the Simple List Display | `349-displaying-the-product-structure-with-the-simple-list-displa.md` (3KB) |
| &nbsp;&nbsp;Processing Objects in List Display | `350-processing-objects-in-list-display.md` (3KB) |
| &nbsp;&nbsp;Copying Documents from the List Display | `351-copying-documents-from-the-list-display.md` (2KB) |
| &nbsp;&nbsp;Copying a Change Object from the List Display | `352-copying-a-change-object-from-the-list-display.md` (3KB) |

### Conversion with SAP Visual Enterprise Generator

| Topic | Section File(s) |
|-------|----------------|
| Conversion with SAP Visual Enterprise Generator | `353-conversion-with-sap-visual-enterprise-generator.md` (2KB) |

### Communication between SAP 3D Visual Enterprise Generator and DM

| Topic | Section File(s) |
|-------|----------------|
| Communication between SAP 3D Visual Enterprise Generator and DM | `354-communication-between-sap-3d-visual-enterprise-generator-and.md` (1KB) |

### Conversion Workflow

| Topic | Section File(s) |
|-------|----------------|
| Conversion Workflow | `355-conversion-workflow.md` (4KB) |
| &nbsp;&nbsp;Document Registration for Conversion | `356-document-registration-for-conversion.md` (1KB) |
| &nbsp;&nbsp;Document Start Conversion | `357-document-start-conversion.md` (1KB) |
| &nbsp;&nbsp;Job Log Monitor Tool | `358-job-log-monitor-tool.md` (1KB) |
| &nbsp;&nbsp;Batch Job for Conversion | `359-batch-job-for-conversion.md` (2KB) |
| &nbsp;&nbsp;Generate PDF from SAP 3D Visual Enterprise (Right Hemisphere) File | `360-generate-pdf-from-sap-3d-visual-enterprise-right-hemisphere.md` (1KB) |

### Display Converted Documents

| Topic | Section File(s) |
|-------|----------------|
| Display Converted Documents | `361-display-converted-documents.md` (4KB) |
| &nbsp;&nbsp;Integration of Viewer and Thumbnail CHIPs in Side Panel | `362-integration-of-viewer-and-thumbnail-chips-in-side-panel.md` (3KB) |

### Selection of Conversion Engine

| Topic | Section File(s) |
|-------|----------------|
| Selection of Conversion Engine | `363-selection-of-conversion-engine.md` (2KB) |

### Integration with SAP Document Management Service, Application Option

| Topic | Section File(s) |
|-------|----------------|
| Integration with SAP Document Management Service, Application Option | `364-integration-with-sap-document-management-service-application.md` (3KB) |

### Creating, Moving, Downloading Documents/Folders (SAP Document Management Service, Application Option)

| Topic | Section File(s) |
|-------|----------------|
| Working with SAP Document Management Service, Application Option | `365-working-with-sap-document-management-service-application-opt.md` (3KB) |
| &nbsp;&nbsp;How to Create Folders | `366-how-to-create-folders.md` (1KB) |
| &nbsp;&nbsp;How to Create Documents | `367-how-to-create-documents.md` (2KB) |
| &nbsp;&nbsp;How to View and Edit Properties of Documents and Folders | `368-how-to-view-and-edit-properties-of-documents-and-folders.md` (2KB) |
| &nbsp;&nbsp;How to Move Documents or Folders from a Source Folder to Target Folder | `369-how-to-move-documents-or-folders-from-a-source-folder-to-tar.md` (1KB) |
| &nbsp;&nbsp;How to Copy Documents from a Source Folder to a Target Folder | `370-how-to-copy-documents-from-a-source-folder-to-a-target-folde.md` (1KB) |
| &nbsp;&nbsp;How to Download Documents and Folders | `371-how-to-download-documents-and-folders.md` (1KB) |
| &nbsp;&nbsp;How to Delete Documents and Folders | `372-how-to-delete-documents-and-folders.md` (1KB) |
| &nbsp;&nbsp;How to Rename Documents and Folders | `373-how-to-rename-documents-and-folders.md` (1KB) |
| &nbsp;&nbsp;How to Check-Out and Check-In Documents | `374-how-to-check-out-and-check-in-documents.md` (3KB) |
| &nbsp;&nbsp;How to Create New Versions of Documents | `375-how-to-create-new-versions-of-documents.md` (1KB) |
| &nbsp;&nbsp;How to Upload URLs as Documents | `376-how-to-upload-urls-as-documents.md` (1KB) |
| &nbsp;&nbsp;How to Search for Documents and Folders | `377-how-to-search-for-documents-and-folders.md` (2KB) |
| &nbsp;&nbsp;How to Maintain Classification Values for Documents | `378-how-to-maintain-classification-values-for-documents.md` (2KB) |
| &nbsp;&nbsp;How to Edit Documents in SAP S/4HANA | `379-how-to-edit-documents-in-sap-s-4hana.md` (2KB) |
| &nbsp;&nbsp;Configuration Settings to Integrate DMS with SAP Document Management Service, Application Option | `380-configuration-settings-to-integrate-dms-with-sap-document-ma.md` (1KB) |
| &nbsp;&nbsp;&nbsp;&nbsp;Configuration Settings for Document Management (DMS) | `381-configuration-settings-for-document-management-dms.md` (8KB) |
| &nbsp;&nbsp;&nbsp;&nbsp;Configuration Settings to Connect SAP Document Management Service, Application Option to Document Management (DMS) | `382-configuration-settings-to-connect-sap-document-management-se.md` (1KB) |

### Integration with SAP Intelligent Product Design

| Topic | Section File(s) |
|-------|----------------|
| Integration with SAP Intelligent Product Design | `383-integration-with-sap-intelligent-product-design.md` (1KB) |

### Configuring & Uploading/Downloading Documents (SAP Intelligent Product Design)

| Topic | Section File(s) |
|-------|----------------|
| Working with SAP Intelligent Product Design | `384-working-with-sap-intelligent-product-design.md` (1KB) |
| &nbsp;&nbsp;Defining a Profile | `387-defining-a-profile.md` (1KB) |
| &nbsp;&nbsp;Creating a Destination | `388-creating-a-destination.md` (1KB) |
| &nbsp;&nbsp;Maintaining the Destination for User Groups | `389-maintaining-the-destination-for-user-groups.md` (1KB) |
| &nbsp;&nbsp;Business Add-In (BAdI) Information | `390-business-add-in-badi-information.md` (1KB) |
| &nbsp;&nbsp;Uploading Documents | `391-uploading-documents.md` (3KB) |
| &nbsp;&nbsp;Downloading Documents | `392-downloading-documents.md` (5KB) |

### Integration with SAP Integrated Product Development

| Topic | Section File(s) |
|-------|----------------|
| Integration with SAP Integrated Product Development | `393-integration-with-sap-integrated-product-development.md` (1KB) |

### Configuring & Uploading/Downloading Documents (SAP Integrated Product Development)

| Topic | Section File(s) |
|-------|----------------|
| Working with SAP Integrated Product Development | `394-working-with-sap-integrated-product-development.md` (1KB) |

### Customizing (SAP Integrated Product Development)

| Topic | Section File(s) |
|-------|----------------|
| Customizing | `396-customizing.md` (1KB) |
| &nbsp;&nbsp;Defining a Profile | `397-defining-a-profile.md` (1KB) |
| &nbsp;&nbsp;Creating a Destination | `398-creating-a-destination.md` (2KB) |
| &nbsp;&nbsp;Maintaining the Destination for User Groups | `399-maintaining-the-destination-for-user-groups.md` (5KB) |
| Business Add-In (BAdI) Information | `400-business-add-in-badi-information.md` (1KB) |

### Uploading Documents

| Topic | Section File(s) |
|-------|----------------|
| Uploading Documents | `401-uploading-documents.md` (3KB) |

### Downloading Documents

| Topic | Section File(s) |
|-------|----------------|
| Downloading Documents | `402-downloading-documents.md` (5KB) |

### Document Info Record Service API

| Topic | Section File(s) |
|-------|----------------|
| Document Info Record Service API | `403-document-info-record-service-api.md` (8KB) |

### Document Info Record

| Topic | Section File(s) |
|-------|----------------|
| Document Info Record | `404-document-info-record.md` (2KB) |

### Document Info Record Description

| Topic | Section File(s) |
|-------|----------------|
| Document Info Record Description | `405-document-info-record-description.md` (1KB) |

### Document Status Value Help

| Topic | Section File(s) |
|-------|----------------|
| Document Status Value Help | `406-document-status-value-help.md` (1KB) |

### Product Object Links

| Topic | Section File(s) |
|-------|----------------|
| Product Object Links | `407-product-object-links.md` (1KB) |

### Change Record Object Links

| Topic | Section File(s) |
|-------|----------------|
| Change Record Object Links | `408-change-record-object-links.md` (1KB) |

### Bill of Material Object Links

| Topic | Section File(s) |
|-------|----------------|
| Bill of Material Object Links | `409-bill-of-material-object-links.md` (1KB) |

### Classification Characteristics

| Topic | Section File(s) |
|-------|----------------|
| Classification Characteristics | `410-classification-characteristics.md` (1KB) |

### Classification Characteristic Values

| Topic | Section File(s) |
|-------|----------------|
| Classification Characteristic Values | `411-classification-characteristic-values.md` (2KB) |

### Classification Class

| Topic | Section File(s) |
|-------|----------------|
| Classification Class | `412-classification-class.md` (1KB) |

### Classification Class Characteristics

| Topic | Section File(s) |
|-------|----------------|
| Classification Class Characteristics | `413-classification-class-characteristics.md` (1KB) |

---

## Answering Rules

1. Never answer a procedural or configuration question from memory — open the section file.
2. Quote transaction codes, table names, BAdI/BAPI names and field names exactly as written in the source.
3. When a section links to a sibling file, follow it if the answer depends on that detail.
4. State the release this reference covers (2025.001) when behaviour is release-dependent.
5. If the answer is not in the references, say so — do not fill the gap with training memory.
