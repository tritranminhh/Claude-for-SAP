# Editing Documents on the Web UI
Source: https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/1317b7d3a93c4763a041b49532666fd7/8b6fd852eaf8aa1ae10000000a44538d.html?locale=en-US&version=2025.001

## Use

On the PLM Web UI, you can use the following default transactions in the **Documents** work center:

- **Create Document**
- **Change Document**
- **Display Document**
- **Open Document Browser**

> **Note**
>
> In the work environment of the work center and control center, you can predefine certain attributes. To personalize your screen, choose the **Edit Work Environment** pushbutton. On the **Generic** tab page, for example, you can enter the default document type.
> In the context menu of individual fields on the PLM Web UI, you can set default values. For example, document version 01. To do this, open the context menu for a field and choose **User Settings** → **Use Current Value as Default**. You can also discard default values in the user settings. For more information, see [Default Settings (PLM Web UI)](41-default-settings-plm-web-ui.md).

## Procedure

**Creating Documents**

1. Choose **Create Document**.
2. Define the document attributes (that is, type, part, number, and version).

   Note that depending on the Customizing settings for the document type, these attributes may be defined manually or automatically.
3. Choose **Continue**.

   You can now process the document according to your requirements.

**Creating Documents by Copying**

1. Choose **Create Document**.
2. Define the document type of the new document that you want to create.
3. Define the source document in the **Copy from** screen area by entering the document, document part, and document version.
4. Choose **Continue**.

   The system creates the new document by copying the data from the source document. You can now process the document according to your requirements.

   > **Note**
   >
   > If you have defined external numbering for the document type in Customizing, you must define the document number when you create a new document. If internal numbering is used, the system automatically creates the document number.

**Changing Documents**

1. Choose **Change Document**.
2. Enter the document attributes (that is, document, document type, document part, and document version).
3. Choose **Continue**.

   The system opens the document in change mode.

**Displaying Documents**

1. Choose **Display Document**.
2. Enter the attributes of the document that you want to display (that is, document, type, part, and version).
3. Choose **Continue**.

   The system opens the document in display mode. Depending on the authorization concept, you can switch to edit mode by choosing the **Edit** pushbutton.

**Opening the Document Browser**

To open the document browser, choose **Open Document Browser**. You can use the document browser to edit document info records, and to manage structures, versions, and statuses.

For more information, see [Document Browser on the Web UI](19-document-browser-on-the-web-ui.md).

## More Information

[Create Document](81-create-document.md)

[Change Document](92-change-document.md)

[Display Document](100-display-document.md)
