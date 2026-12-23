# Creating Documents
Source: https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/1317b7d3a93c4763a041b49532666fd7/085e1e53f7e59254e10000000a4450e5.html?locale=en-US&version=2025.001

## Context

You can create new documents in a folder using the functions in the navigation area.

## Procedure

1. Select a folder in the navigation area.
2. In the **Content Area**, choose **Document** → **Create**.

   The **Create Document** dialog box appears.
3. Enter mandatory data (for example, document number, type, part, and version) and confirm your entries with **OK**.

## Results

The system creates the new document in the selected folder.

> **Note**
>
> Document browser on the PLM Web UI is generally available and access to it is provided by the role `SAP\_PLMWUI\_DISCRETE\_MENU2`. For specific object-related authorizations, access control management is used for documents and other PLM objects on the PLM Web UI.
> Access control lists that are used for document management on SAP GUI and SAP Easy Document Management are not supported for the PLM Web UI. Therefore, the Customizing transaction `DCSWITCH` and the three options **Browser flag**, **ACL flag**, and **Edit ACL** are not relevant for the PLM Web UI.
