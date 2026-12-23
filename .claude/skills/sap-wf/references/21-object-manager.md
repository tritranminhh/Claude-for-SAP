# Object Manager
Source: https://help.sap.com/docs/ABAP_PLATFORM_NEW/a602ff71a47c441bb3000504ec938fea/4ef29f397fec2f9be10000000a42189d.html?locale=en-US&version=202510.001

## Use

You use the **object manager** to search for and select objects that you want to display or edit.

## Prerequisites

You are familiar with the validity concept of the application. The validity concept determines which objects you can find during a search.

## Features

The **object manager** consists of the **search area** and the **selection area**.

![diagram](images/21-object-manager-img1.png)

- The search area contains one or more search functions for each object type, for example the **Search Term** and **Structure Search** functions. These search functions are marked with. In addition, the object type itself can have a search function. The object types are marked with the respective object type-specific icon.

  > **Note**
  >
  > If necessary, you can add more object types and search functions in customizing. You can also change the sequence of the search functions. For more information, see the Implementation Guide (IMG) under **Personnel Management** → **Global Settings in Personnel Management** → **Settings for Object Manager** or the IMG for **Organizational Management**.
- In the search area, you can create search variants, so that you can reuse search criteria or hit lists that you have compiled. These search variants are marked with.
- In the selection area, the system displays the objects that you searched for and found. Depending on the search function, this can be a hit list or a structure.
- You can use and to scroll through search results in the selection area.
- You can completely hide or display the **object manager**. The other screen areas are then resized accordingly. Choose **Settings** → **Show Object Manager** or **Hide Object Manager**.
- You can use to increase or reduce the size of the selection area, in order to show more hits. As you do so, the search area is hidden or displayed accordingly.

  > **Note**
  >
  > The system saves the last settings that a user makes relating to screen size as well as the last object selection, and these are available the next time the user calls the transaction.
  > You can reset these settings and the last object selection by using the report RH\_DELETE\_OM\_USER\_SETTINGS. Note that the reset takes place across all applications. For more information, see the report documentation.
- You can call up **generic object services** for a selected object by calling the context menu. To do this, select an object in the selection area with the right mouse button and choose **Generic Object Services**. For more information about generic object services, see [List of Object Services](https://help.sap.com/docs/ABAP_PLATFORM_NEW/a602ff71a47c441bb3000504ec938fea/4d08a15434320288e10000000a42189e.html?locale=en-US&version=202510.001).
