# Displaying the Product Structure
Source: https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/1317b7d3a93c4763a041b49532666fd7/99e8e4535dd4414de10000000a174cb4.html?locale=en-US&version=2025.001

## Use

New technical functions in the graphical user interface (GUI) allow you to process and view the product structure in simpler and easy-to-use ways. This display is based on the OLE custom control (OCX control).

This new display version is set up as default in the SAP System under [Settings for the Product Structure](330-settings-for-the-product-structure.md). The Product Structure Browser creates any easy-to-use directory of all the objects that are related in the for of a tree structure. Yo u can then use the graphical main tenance functions in this tree structure.

> **Note**
>
> This new display version requires a 32 bit based Windows operating system. If you do not have this operating system installed you can only use the simple list display.
> **See also:**[Displaying the Product Structure in a List](349-displaying-the-product-structure-with-the-simple-list-displa.md)

## Prerequisites

You must have a 32 bit Windows operating system installed.

You are in the **Product Structure Browser**. **Initial screen.**

**See:**[Product Structure Browser](323-product-structure-browser.md)

## Procedure

1. Enter in the **Product Structure Browser: Initial screen** a selection date or [parameter values](333-entering-values-for-parameter-effectivity.md) for the parameter effectivity.
2. Select a [filter](324-product-structure-filters.md) or maintain a [private filter](326-defining-private-filters.md).
3. If you do not want to display all the relation nodes, rather only certain ones select **(Settings).**
4. The [Product structure settings](330-settings-for-the-product-structure.md) dialog box appears.
5. Set the indicator **Display relationships in context menu** and select **Continue**.
6. The **Product Structure Browser: Initial screen** screen reappears.
7. Choose an object type (for example, material) and enter the key data.
8. **See:**[Selecting Initial Object using a Stack](332-selecting-initial-object-using-stack.md)
9. Start the product structure explosion by choosing **Continue**.
10. In the following processing situations you will also see the dialog box **Parameter effectivity**:

    You have not yet entered any parameter values. The initial object as a material or a class that was processed with a change number. The effectivity of the change number was set by parameter values.

    Enter the parameter values in the dialog box and select **Continue**.

    **See:**[Entering Values for Parameter Effectivity](333-entering-values-for-parameter-effectivity.md)
11. The **Product structure** screen reappears. **< Effectivity date >.**

## Result

On the **Product structure** screen **: <Effectivity date>** will display the structure of the object based on the chosen explosion criteria, such as effectivity date. All the objects are listed that are related to the initial object.

> **Note**
>
> **Example**
> The filter key is displayed in the header when a filter is active, such as **Product structure**. **Filter F-1-L; Effectivity date 20.Feb.2000**.
> Only selected data is shown when the filter is active.

**Further Activities**

The following overview shows the activities you can use to process the product structure or the listed objects.

|  |  |
| --- | --- |
| **Function** | **Use** |
| [Processing the Product Structure (General)](334-processing-the-displayed-product-structure.md) | The function bar only contains functions that can be called up for processing the entire tree structure.  For example, you can process display variants or check whether an object appears more than once in the structure. |
| [Processing Objects](336-processing-objects-of-a-product-structure.md) | You can only call object related functions by using the **context menu**. For example, you can use SAPoffice to send a document to another user. |
| [Copying Objects using Drag and Drop](337-copy-objects-using-drag-and-drop.md) | You can only transfer an object from the product structure into a master record or another structure by means of the mouse. |
| [Displaying Original Application File with a Viewer](344-displaying-an-original-application-file-with-the-viewer.md) | You can use the integrated viewer to view individual original application files in 2D or 3D formats. |
