# Navigation Area in Document Browser
Source: https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/1317b7d3a93c4763a041b49532666fd7/13cfd3583ea3489eab117d3058cfbe3e.html?locale=en-US&version=2025.001

## Use

In the navigation area in document browser, you can create and manage folders, and organize document info records (DIRs) within folders.

## Prerequisites

You have defined document types for folder creation in Customizing for **Logistics – General** under **Product Lifecycle Management (PLM)** → **PLM Web User Interface** → **Objects in PLM
Web UI** → **Document in PLM Web UI** → **Define Document Types for Folder Creation**.

> **Note**
>
> The default folder type **FOL** is delivered with the standard installation.

## Features

**Folder**

By choosing **Folders**, you can manage the structure of folders and documents by performing the following tasks:

- **Find**: You can search for a specific folder or range of folders using the folder descriptions and/or numbers.
- **Add Folder(s) from Search**: You can add existing folders to the list in the navigation area, if the document type has been defined as a folder type in Customizing.
- **Create Folder**
- **Create Hyperlink**
- **Cut**
- **Copy**
- **Remove Link**
- **Paste**
- **Paste Link**: You can paste the copied parent folder as a link. Child folders and documents are not changed.
- **Paste Special**: This feature allows you to use an existing document structure as a template to create a new target document structure. You can modify the following information for the new structure:

  - Description
  - Target document type
  - Levels to copy
  - Change number
  - Owning context
  - Check boxes (for copying from source document to target document):

    - Attach originals
    - Copy classification
    - Copy object links
    - Copy long text (mandatory by default)
- **Mark for Deletion**: You can set a deletion indicator for a document. Once set, you can no longer access the document via the document browser, but the document still exists in the system. If you want to delete the document permanently from the system,
  you must choose **Delete**.

  > **Note**
  >
  > To remove the deletion indicator, on the Web UI choose **Change Document**, select the document, and deselect the **Mark for Deletion** checkbox.
- **Delete**: You can delete DIRs from the system permanently if you have the **Change Document Structure** role authorization.

  > **Note**
  >
  > You can delete only one DIR at a time.
- **Mass Download**: In the dialog box, you must specify the following:

  - A local file path as the target for downloading files
  - **Download Last Checked In Originals** (checkbox):

    - If selected, the system downloads only the last checked-in version of the selected files.
    - If deselected, the system downloads all originals that have been checked in.
  - Work station application types: For the selected folder, the system displays the application types used to check in the originals for all folders and documents in the folder structure. To download the desired originals, you select one or more application types.

  **Mass Download Log**: To access this feature, select a folder and choose **Mass Download Log**. A dialog window appears that displays download success and failure logs that you access via separate tabs.
- **Where Used List** (for both version-dependent and version-independent objects): Displays a list of all the parent folder or folders to which the selected folder belongs.

**Levels**

By choosing **Levels** in the navigation area, you can control how nested folders are displayed or hidden in your structure. Once you select a folder, you can view all the sub-folders and DIRs that it contains in the [content
area](21-content-area-in-document-browser.md) of the document browser.

**Settings Link**

When you choose **Settings**, a dialog box appears that contains the following functions:

- In the **Options** section, you can do the following:

  - Hide the navigation area table

    > **Note**
    >
    > To display the navigation area again after you have hidden it via the **Hide Table “Navigation Area”** link, right-click and choose **Restore Table “Navigation Area”** under **User Settings** → **Invisible
    > Elements**. (You use this same procedure to re-display the content or details areas if hidden and any hidden table columns.)
  - Specify the number of rows to display in the table
  - Allow or disallow horizontal scrolling
  - Activate or deactivate the access key
- In the **Hidden Screen Elements** section, you can re-display any screen elements you may have hidden, such as navigation table columns or the content or details area.
- In the **Sort Grouped Columns** section, you can organize (hide or display) navigation table columns.

  > **Note**
  >
  > You can also move a hidden column in the available grouped columns list back into the displayed grouped column list by choosing its **Restore Table column “<Name>”** link in the **Hidden Screen Elements** section.
- In the **Advanced Options** section, you can choose to **Reset User Settings for Running Application**.

**User Settings (Right-Click Functions)**

Right-clicking in the navigation table allows you to access the same functions provided via the **Settings** link, except that you can call up the following sections separately under **User Settings**:

- Hide navigation area
- Restore hidden elements
- Activate/deactivate the access key

> **Note**
>
> By choosing **More...** under **User Settings**, you call up the full settings window in which you can organize table columns and access advanced options.

Right-clicking also calls up the following help links:

- Display / Hide Quick Help
- More Field Help
- Technical Help

Right-clicking in the header of a table column allows you to hide that column. You can re-display the column either via the **Settings** link or by right-clicking and choosing the hidden column link under **User Settings** → **Invisible Elements**.
