# Classifying a Document in the Document Info Record (PLM Web UI)
Source: https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/1317b7d3a93c4763a041b49532666fd7/4cea0653f508d560e10000000a44176d.html?locale=en-US&version=2025.001

## Use

In the document info record, the following tab pages enable you to select the required classes and enter the corresponding characteristics:

- **Classes** tab page: On this tab page, you select the class type and the required class.
- **Characteristic Values** tab page: On this tab page, the system displays the characteristics that belong to the class selected on the
  **Classes** tab page. If you do not select a class, the system uses the default class and the corresponding characteristics.

You can define the default class in Customizing for
**Document Management** in the
**Define Document Types** Customizing activity.

## Prerequisites

For more information, see
[Before you Classify a Document](269-before-you-classify-a-document.md).

## Procedure

**Specifying Classes**

1. Open a document in change or create mode on the PLM Web UI.
2. On the
   **Classes** tab page, specify the class type in the
   **Class Type** field.

   There are two main class types for documents:

   - 017
     **Document Management**
   - 201
     **Document (Configurable Objects)**
3. Enter the class in the table and choose
   **Enter**.

   You can also search for a class using the input help. If you have specified a default class in Customizing, this class is automatically displayed in the
   **Classes** table.

   When you choose the class name, the system displays the class. You can delete a class from the table by choosing the
   **Delete Class Assignment** pushbutton.
4. Save the document.

> **Note**
>
> Until you have assigned values to the classes, the
> **Status** icon to the right of the
> **Classes** tab page displays the message
> **Incomplete According to System**.

**Entering Characteristic Values**

1. On the
   **Characteristic Values** tab page, select the class type.

   Note that this is necessary only if multiple class types are assigned to the document.

   The system displays the characteristics that belong to the class specified on the
   **Classes** tab page.
2. Enter the relevant characteristics.

   If predefined characteristics exist, you can select them from the input help.
3. Save the document.

> **Note**
>
> If you then choose the
> **Check Entries** pushbutton, the system updates the
> **Status** icon on the
> **Classes** tab page to
> **Released**.
