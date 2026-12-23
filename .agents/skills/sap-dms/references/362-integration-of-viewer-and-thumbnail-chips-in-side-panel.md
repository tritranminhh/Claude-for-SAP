# Integration of Viewer and Thumbnail CHIPs in Side Panel
Source: https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/1317b7d3a93c4763a041b49532666fd7/77ec23b65f1d414a9623160d276dacfd.html?locale=en-US&version=2025.001

## Use

You implement the role Side Panel: Logistics (**SAP\_BSSP\_LO\_SIDEPANEL\_EXT**)
to view the thumbnail and viewer Collaborative Human Interface Parts (CHIP) in SAP Business Client
on the side panel.

This role supports the following business objects:

- Material
- Document
- Sales order
- Quality notification

> **Note**
>
> If you want to implement any other object you can implement the BAdI interface IF\_EX\_BSSP\_TAGGING\_SERVICE.

## Prerequisites

You have installed the following:

- SAP Business Client 3.5 or higher
- SAP Logon 720 patch 9 or higher

## Process

**Tagging for Classic Application in SAP Business Client**

Screen fields are tagged so that SAP Business Client reads these fields from the SAP GUI
application and transfers data to the CHIPs in the side panel. This enables communication of SAP GUI
application with the side panel.

> **Note**
>
> Tagging information is delivered by SAP for many screen fields in various transactions. Therefore this step must be performed only if the tagging information is not available. SAP’s tagging data is stored in the view cluster NWBC\_VS\_GUI\_TAG.

1. In SAP Business Client, call the SAP GUI transaction for which you want to define tags.
2. Start the SAP GUI Property Collector by pressing the `<ctrl>` key and help on the menu bar. Choose **Tools** → **SAP GUI Property Collector** for collecting the SAP GUI fields
   that should be tagged.
3. Choose **Select from Screen**. Choose the primary mouse button and keep it pressed and select the fields on the SAP GUI screen. All selectable fields are highlighted.

   Choose **Add to Collection**. Add all
   the required fields.

   From the **Property Collection** select all the fields and choose **Copy to Clipboard**.
4. Transfer the fields from the clipboard to the Customizing activity **Define Additional SAP GUI Tags**. The customizing view is NWBC\_VC\_GUI\_TAG.

   For each field, enter the data for **Tag**, **Lifetime**, **Data
   Element**, and **Package**.

   Context key for the side panel with which the viewer is opened is tagged to the tag /BCV/:CONTEXT\_KEY. You can change this in the Customizing or provide a constant value to the context key in the Customizing or configuration of the CHIP.

   > **Note**
   >
   > **Example**
   > For material you can enter data as follows:
   > |  |  |
   > | --- | --- |
   > | Tag | /BCV/:CONTEXT\_KEY |
   > | Property | Value: /PLMU/MATERIAL |
5. If you want to view objects that are not the focus objects in the side panel, you can enhance the side panel through a BAdI interface IF\_EX\_BSSP\_TAGGING\_SERVICE.

   To view an object from another focus object, refer to the section **Creating a Side Panel for a Transaction Without a Side Panel** in the topic **Enhancing the Side Panel**.
6. You do not have to create an application configuration for the side panel. Instead, for example, to use material as a focus object, you can assign the application configuration BSSP\_SP\_VISUAL\_ENTERPRISE\_MATNR.
7. By default, the CHIPs have the dimension 300 X 300 pixels. You can change these predefined dimensions in **Settings** under **Options** menu of the CHIPs.
8. Save your entries.
