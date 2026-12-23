# General Data
Source: https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/1317b7d3a93c4763a041b49532666fd7/9384d852eaf8aa1ae10000000a44538d.html?locale=en-US&version=2025.001

## Use

On the **General Data** tab page, you can create, change, and display data that belongs to the document info record. You can also process the related original application files.

## Features

The data provided on the **General Data** tab page includes the following.

**Description and Long Text**

In the **Description** field, you can enter a freely defined text with a length of up to 40 characters. The system also automatically uses the description as the long text. If required, you can add information to the long text. For example, if you want to provide additional information about the document and you need more than 40 characters. To edit or delete an existing long text, choose the **Long Text** pushbutton.

> **Note**
>
> The description and long text are language-dependent, that is, they are displayed only in the current logon language. For example, if you are logged on in English, the description and long text are displayed only in English.

You can enter descriptions and long texts in multiple languages on the **Descriptions** tab page (see [Descriptions](13-descriptions.md)).

For more information, see [Creating Descriptions (PLM Web UI)](44-creating-descriptions-plm-web-ui.md).

**Document Status**

You can change the status of a document on the **General Data** tab page. When you create a document, the system automatically sets a status of the type **Primary status** (P) or **Initial status** (I), depending on how the status network has been set up in Customizing. If the maturity level of the document requires a status change, you can set the required status in the **Document Status** field by selecting the relevant value from the input help. The input help contains only those status values that can be set according to the current status of the document. After selecting and confirming the required status, you must save the document.

> **Note**
>
> The **Release Status** checkbox and the corresponding traffic light indicate whether the document is released (depending on how the status network has been set up in Customizing). If the traffic light is green and the checkbox is selected, the document has been released. If the traffic light is red and the checkbox is not selected, the document has not been released yet.

You can also change the document status on the **Status** tab page. For more information about this tab page and about the document status on the PLM Web UI, see [Status](14-status.md).

**User**

The user who is responsible for the document is displayed in the **User** field on the **General Data** tab page. When you create a document, the system enters your user name by default. You can overwrite this name with any user name defined in the SAP system.

Note that the SAP user entered in the document can process the document. However, the authorization concept and the settings in the status network determine whether that user and other users can change the document.

For more information, see [Definition of Responsibility](46-definition-of-responsibility.md).

By setting up the status network accordingly, you can define that the system changes the user automatically when the document status changes. For more information, see [Defining Statuses](50-defining-statuses.md).

**Change Number and Valid-From Date**

A document can be part of a change process. You can therefore assign a document to a change number and its related valid-from date. On the **General Data** tab page, you enter the change number in the **Change Number** field. If you do not know the change number, you can search for it using the input help. When you enter the change number, the system automatically enters the valid-from date from the change master in the corresponding field.

For more information, see [Engineering Change Management in Document Management](277-engineering-change-management-in-document-management.md).

**Superior Document**

You can define a document hierarchy by specifying a superior document in your document. Note that to do this, you must set up the **Superior Document** field accordingly in Customizing for the document type (that is, as an optional or required field).

For more information, see [Defining a Superior Document](72-defining-a-superior-document.md).

**Document Structure**

If a document is related to other documents, you can create a document structure on the PLM Web UI. If a document is in a structure, the system automatically selects the **Document Structure** checkbox on the **General Data** tab page. You use the document browser to create document structures.

For more information, see [Document Browser on the Web UI](19-document-browser-on-the-web-ui.md) and [Document Structures](215-document-structures.md).

**Originals**

You can process originals on the **General Data** tab page in the **Originals** screen area and on the **Originals Processing** tab page. An original is a file, for example, an output file from a Microsoft Office application. In the process of creating a document, the original may need to be modified many times. You can assign one or more originals to a document.

For more information, see [Originals Processing](17-originals-processing.md).
