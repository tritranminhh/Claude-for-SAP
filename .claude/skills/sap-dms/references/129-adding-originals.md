# Adding Originals
Source: https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/1317b7d3a93c4763a041b49532666fd7/8f980e53aa16b40ce10000000a44176d.html?locale=en-US&version=2025.001

## Context

You can assign an existing original that is stored on your front-end computer to a document on the PLM Web UI.

## Procedure

1. Open a document on the PLM Web UI in create or change mode.
2. On the
   **Originals Processing** tab page or in the
   **Originals** screen area of the
   **General Data** tab page, choose the
   **Add Original** pushbutton.

   The system opens the
   **Select Original** dialog box.
3. Choose
   **Browse** to navigate to the file, and then double-click the file.

   The system makes the required entries in the
   **Select Original** dialog box (for example, the file path).
4. To confirm the selected original, choose
   **OK**.
5. Select the workstation application for the original and confirm by choosing
   **OK**.

   Note that this step is necessary only if you have set up multiple workstations (see
   [Workstation Application for Processing Originals](117-workstation-application-for-processing-originals.md)).
6. Save the document.

## Results

The original is assigned to the document, but it has not been checked in yet (that is, the original is not stored in a secure area yet).

> **Note**
>
> The check-in status of the original is indicated by a lock icon in the
> **Check-In** column of the
> **Originals** table. If you have added an original, but you have not checked it in yet, the lock icon is open. When you have checked it in, the lock icon is closed.
