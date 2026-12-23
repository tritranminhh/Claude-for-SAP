# Document Browser on the Web UI
Source: https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/1317b7d3a93c4763a041b49532666fd7/30e140685f73426ea3a32389fa3597b9.html?locale=en-US&version=2025.001

## Use

Document browser allows both occasional and power users to create, change, and display document info records (DIRs). In addition, you can use document browser to manage the following in a DIR:

- Structures
- Versioning
- Statuses
- Details (in the context of a document structure)

You can also use document browser to link DIRs with business objects in other SAP applications.

## Implementation Considerations

- You have activated the business function **PLM Web User Interface 3** (`/PLMU/WEB\_UI\_3`).
- Users have access authorization to create, change, or display DIRs on the PLM Web UI.
- You have defined document types for folder creation in Customizing for **Logistics General** under **Product Lifecycle Management** → **PLM Web User Interface** → **Objects in PLM Web UI** → **Document in PLM Web UI** → **Define Document Types for Folder Creation**.

## Integration

- Document browser is integrated with DIRs to allow you to arrange them in a hierarchical structure. In addition, document browser is integrated with the following objects on the PLM Web UI:

  - Authorizations
  - Change numbers
  - Classification objects
- Business Context Viewer (BCV) is available.
- **Open Document Browser** can be accessed via the context menu, via the DIR editing drop down box **You can also**, and via the personal object worklist (POWL) in the **Documents** work center.
- External partners can access the document browser through the DMZ scenario.
- A sample role, `SAP\_PLMWUI\_DESIGNER3`, is part of the
  standard delivery. In addition to creating documents and folders, copying
  and pasting, and so on, an engineer assigned to this role can change
  structures created in CAD applications and can permanently delete documents
  from the database.

## Features

Document browser allows you to create, change and manage document structures or documents in the context of a document structure. You can access document structures via the following:

- CAD desktop in the back-end system
- **SAP Easy Document Management** (UI and application embedded in Windows Explorer for power users who prefer not to work in the back-end system)
- Object navigator applications on the PLM Web UI

You can now maintain document structures on the PLM Web UI using document browser, which you can access either via the **Documents** work center or via other PLM Web UI applications.

Document browser contains the following three UI elements:

- Navigation area
- Content area
- Details area

**Global Functions Toolbar**

Document browser uses a global toolbar that appears at the top of the screen, containing the following functions:

**Save**

Choose **Save** to save all your work, whether performed in the navigation, content, or details areas.

**Check Entries**

Checks if the values maintained for fields in the details area are correct and if there are any mandatory fields to be maintained.

**Assign Change Number**

You can manually assign change numbers in the global toolbar to create structures for folders and DIRs. The change number is also used to track changes you have made to structures by cutting and pasting, removing document links, marking for deletion, and so on.

> **Note**
>
> - You can configure **Change Number** to be a mandatory field for a specified document type in Customizing for **Cross-Application Components** under **Document Management** → **Control Data** → **Define Document Types**.
> - The **Change Number** field does not appear in the **Create Document** dialog box. If you maintain **Assign Change Number** in the global toolbar, a change number is automatically generated for the structure or document you create. This change number is displayed in the **Details** area for the folder or DIR you have created.

**Additional Functions**

> **Note**
>
> - When accessed using the global toolbar, the functions listed below can be applied only to the DIR displayed in the details area.

You can select one or more documents and choose **Additional Functions** in the content area to execute the following:

- **Add to Engineering Record**
- **Add to Favorites**
- **Change Authorization(s)**
- **Add to Transfer List**

**“You can also”**

You can execute the following functions by choosing **You can also**:

- **Display Engineering Record**
- **Display Document**
- **Display in Object Navigator**
- **Change Engineering Record**
- **Change Document**
- **Create Engineering Record**
- **Create Document**
- **Copy Document**

**Navigation Area**

The navigation area offers various options for managing folder structures. In this area, you can do the following:

- Create, copy, cut, and paste folders
- Copy and paste a complete folder structure by using the **Paste Special** feature (for example, copy with or without originals, classification, or object links)
- Add folders from search results to public or private root folders
- Perform a search against description and number, and show the results in the folder structure
- Display the where-used list (with or without dependence on the version)
- Perform a mass download of folder content to a local file system
- Personalize the navigation area to display or hide columns
- Display the number of subfolders and documents in the **Contents** column

For more information, see [Navigation Area in Document Browser](20-navigation-area-in-document-browser.md).

**Content Area**

The content area visualizes all subfolders and documents of a folder that you have selected in the navigation area. In this area, you can do the following:

- Create new documents and document versions
- Cut, copy, and paste documents
- Remove links and delete documents
- Perform mass status changes for documents
- Show or hide classification
- Show or hide the details area
- Add documents from search results
- Perform a where-used check
- Send an email with a hyperlink

Note that you can use a Business Add-In to personalize the explosion of the content area (for example, show latest version, released version, or documents with original). For more information, see the Business Add-In **BAdI: Definition of Explosion Settings for Document Browser Objects** in Customizing for **Logistics – General** under **Product Lifecycle Management (PLM)** → **PLM Web User Interface** → **Objects in PLM Web UI** → **Document in PLM Web UI**.

For more information, see [Content Area in Document Browser](21-content-area-in-document-browser.md).

**Details Area**

The details area displays all relevant information for an individual document that you have selected in the content area. In this area, you can do the following:

- Change all attributes of the document

  Note that when you change a document, the document is locked in the details area, but other folders and documents in the structure are not locked.
- Use the **Previous** and **Next** pushbuttons to access the documents shown in the content area
- Perform document redlining with the embedded SAP 3D Visual Enterprise Viewer
