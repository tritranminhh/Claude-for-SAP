# Creating Document Templates
Source: https://help.sap.com/docs/ABAP_PLATFORM_NEW/a602ff71a47c441bb3000504ec938fea/4f30756d84f318c8e10000000a42189e.html?locale=en-US&version=202510.001

## Prerequisites

The PC application on which the template is to be based must be installed locally on your PC.

To create new document templates, the workflow definition must have been saved
**at least once**.

## Context

Document templates determine the appearance of PC documents created in the workflow. The document created is based on one of the templates available, and can contain container elements of the workflow container or system fields as variables.

## Procedure



1. Open the PC application by choosing the entry
   **Double-click to create** in the
   **Document templates** tray by double-clicking or choose
   in the step definition of the document generation.

   The PC application that you last used to create a template is opened in the Workflow Builder. The system fields and the container elements of the workflow container are offered for selection in the navigation area. They can be transferred into the template by double-clicking.

   > **Note**
   >
   > You cannot use any multiline container elements in your template.
   > All relationships created between container elements/system fields and the document template are displayed in the object area.

   > **Note**
   >
   > It is not possible to insert system fields and container elements into all types of document template.
2. If you want to create a document template of a different class, select
   and choose the new type of document template.
3. Select
   to assign a name for the document template.
4. Create the document template in the usual way in your PC application. You can use all the functions of the PC application.
5. Insert container elements and/or system fields from the object area into your template by double-clicking. These fields are replaced with the content of the container elements/system fields at runtime.
6. Choose
   to save your document template.

   > **Note**
   >
   > You can only save the document template from your PC application as a local copy on your PC.
