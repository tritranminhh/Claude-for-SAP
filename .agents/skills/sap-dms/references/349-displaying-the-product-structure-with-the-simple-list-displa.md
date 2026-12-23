# Displaying the Product Structure with the Simple List Display
Source: https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/1317b7d3a93c4763a041b49532666fd7/5de8e4535dd4414de10000000a174cb4.html?locale=en-US&version=2025.001

## Use

The simple **list display** contains a concise list of all the related objects in the form of a tree structure.

**See:**[Settings for Product Structure](330-settings-for-the-product-structure.md)

## Prerequisites

You are in the **Product Structure Browser**. **Initial screen.**

**See also:**[Product Structure Browser](323-product-structure-browser.md)

## Procedure

1. Enter in the **Product structure browser: Initial screen** a selection date or parameter values for the parameter effectivity.
2. Select a filter or maintain a private filter.
3. Select **(Settings).**
4. The **Product structure** dialog box appears. **Settings.**
5. Reset the indicator **New display version** and select **Continue**.
6. The **Product Structure Browser** screen reappears. **Initial screen.**
7. Select the tab page for the object type that you want to use as an initial object (for example, material).
8. Enter the key data.
9. **See also:**[Selecting Initial Object using a Stack](332-selecting-initial-object-using-stack.md)
10. Start the product structure explosion by choosing **Continue**.
11. In the following processing situations you will see the dialog box **Parameter effectivity**:

    The initial object as a material or a class that was processed with a change number. The effectivity of the change number was set by parameter values.

    Enter the parameter values in the dialog box and select **Continue**.

    **See:**[Entering Values for Parameter Effectivity](333-entering-values-for-parameter-effectivity.md)
12. The **Product structure** screen reappears. **< Effectivity date >.**

## Result

On the **Product structure** screen **: <** Effectivity date> will display the structure of the object based on the chosen explosion criteria, such as effectivity date. All the objects are listed that are related to the initial object.

The filter key is displayed in the title bar when a filter is active. Only chosen data is normally displayed when a filter is active.

> **Note**
>
> **Example**
> Header with an active filter: **Product structure: Filter F-1-L; Effectivity date 02.20.2000**

On the **Product structure** screen **: <Effectivity date>** you can execute additional functions for the objects:

- General functions (See [Processing Objects for a Product Structure](336-processing-objects-of-a-product-structure.md) )

- Object specific functions such as

- [Processing Objects in List Display](350-processing-objects-in-list-display.md)
- [Copying a Change Object from the List](352-copying-a-change-object-from-the-list-display.md)
- [Displaying Original Application File with a Viewer](344-displaying-an-original-application-file-with-the-viewer.md)
