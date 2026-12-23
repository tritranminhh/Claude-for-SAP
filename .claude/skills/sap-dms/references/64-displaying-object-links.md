# Displaying Object Links
Source: https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/1317b7d3a93c4763a041b49532666fd7/4986e752dc60287ee10000000a44176d.html?locale=en-US&version=2025.001

## Displaying Object Links on the SAP GUI

1. On the
   **Basic data**screen, choose
   **Extras** → **Object link**.

   You see the
   **Object Selection** dialog box. This dialog box contains all the types of SAP objects that can be linked to documents of the current document type. The objects for which links exist (for example, material) have an indicator against their description.
2. Choose the description of the SAP object (for example, material), for which you want to display the existing object links.
3. Press
   **Choose**.

   You see the
   **Object Links** dialog box, containing a list of all the objects linked to the document (for example, material master records MAT-01, MAT-02).

   - If you want to display a list of all the documents that are linked to the selected object (such as material master), choose
     **Documents**.

     The document you are currently processing is highlighted. From this list, you print all the document info records or the list.
   - You can display the master records of objects linked to your document by choosing
     **Display**.
4. Go back to the
   **Basic data** screen.

## Displaying Object Links on the PLM Web UI

When you open the
**Object Links** tab page, it displays all objects that are currently linked to the document. To open a specific link, select the relevant object type using the input help. The system displays all object links that exist for this object type. To navigate directly to the object from the document, click the object link.

> **Note**
>
> On the PLM Web UI, not all object types that are linked in the document can be opened directly from the document. You can open the object only if the object type exists in the PLM Web UI environment (for example, materials).
