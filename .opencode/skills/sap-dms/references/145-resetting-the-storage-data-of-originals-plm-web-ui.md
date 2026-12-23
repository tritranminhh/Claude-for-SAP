# Resetting the Storage Data of Originals (PLM Web UI)
Source: https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/1317b7d3a93c4763a041b49532666fd7/dce60453648a2451e10000000a44538d.html?locale=en-US&version=2025.001

## Use

You can reset the check-out of an original application file. This enables you to undo changes that you have made to the original after you checked it out of the secure storage area.

You can undo all changes that you have made up to the last change status after the original was placed in secure storage. The original file is not retrieved from these storage locations. The storage data entries for the original application file in the document info record are reverted to their pre-change state.

> **Note**
>
> **Example**
> You have checked an original application file into the SAP storage category of the content server. You have to make more changes, so you process this original application file on a local client with the original in edit mode. While you are changing the file, the file is destroyed or you discover that you have made numerous errors over a period of time. You can reset the check-out so that the original is retained in its previous state (that is, when you last checked it into the secure storage area).
> When you reset the check out, the lock icon is closed again and the original in the storage category is not overwritten. In addition, the last content version is set to active again.

## Prerequisites

You have checked the original application file into a secure storage area. You have subsequently checked it out for editing.

## Activities

On the
**General Data** tab page in the
**Originals** screen area, or on the
**Originals Processing** tab page, select the original in the table and choose the
**Reset Check-Out** pushbutton. Save the document.

When you reset the check-out, the system does not overwrite the original in the secure storage area. The original is displayed as checked in, that is, the lock icon is closed again. If you are using content versions and you have specified in Customizing that the system creates a new version every time the original is checked in, the system
**does not** create a new version. Instead, it reactivates the previous content version.

The system determines the data carrier on which the original application file was last stored and copies the description of this data carrier as the storage location.
