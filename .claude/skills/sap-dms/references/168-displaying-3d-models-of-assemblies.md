# Displaying 3D Models of Assemblies
Source: https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/1317b7d3a93c4763a041b49532666fd7/5969bd534f22b44ce10000000a174cb4.html?locale=en-US&version=2025.001

You are in the Engineering Workbench overview for items.

1. Click.

The dialog box **EWB: Options** appears.

1. Select in the tab page **Browser** the option **Digital Mock-up**.

In this way you ensure that the BOM in the object browser is displayed on a key date, this means that only change status is displayed for each BOM item.

1. Click.

1. Enter the change number or the key date in the dialog window that appears and select.

The object browser is displayed in the left screen section. There you find the column with the heading **DMU** (Digital Mock-Up). In this column a check-box appears for each component.

> **Note**
>
> If you do not see the column **DMU** you must increase the size of the screen section of the object browser to the right.

You can use the check-boxes to hide or display individual components in the **DMU** column or use the context menu.

**Displaying Components Using Check-Boxes**

Click on the check-box to display or hide a component. The viewer is displayed as soon as the first check-box is activated.

You can see which assemblies and components are currently being displayed in the viewer by looking at the check-boxes.

> **Note**
>
> When you activate the check-box for an item, the system automatically activates the check-boxes for the subordinate assembly. This displays that the data came from this assembly.
> The advantage of this is that you can always recognize which assembly’s data is currently being displayed, even when you collapse the partial tree under the assembly.

**Displaying Components Using the Context Menu**

The context menu is displayed when you click with the right-hand mouse button on a BOM header or an item. The following commands are available in the context menu:

|  |  |
| --- | --- |
| **Command** | **System activity** |
| DMU: Display item again | Delete the display in the viewer and display the individual components |
| DMU: Add items | Display another component in the viewer while considering the components that are already displayed |
| DMU: Highlight items | Highlight components in the viewer |
| DMU: Hide item | Hide item in viewer |
| DMU: Display item | Show an item again that you had hidden with the c ommand **DMU: Hide item** |

**See also:**

[Highlighting Components](https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/1317b7d3a93c4763a041b49532666fd7/5369bd534f22b44ce10000000a174cb4.html?locale=en-US&version=2025.001)
