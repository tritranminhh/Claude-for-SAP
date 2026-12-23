# Displaying Dependencies using Context Menus
Source: https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/1317b7d3a93c4763a041b49532666fd7/37e6e4535dd4414de10000000a174cb4.html?locale=en-US&version=2025.001

## Use

In the standard SAP S ystem all dependencies of an object are displayed as nodes in the tree structure. If document links and BOMs exist to a document then relation nodes are in the tree structure for documents and BOMs.

You can make the settings for the new display view so that the dependencies to be displayed can only be chosen from context menus.

## Prerequisites

You must have a 32 bit Windows operating system installed.

You are in the **Product Structure Browser**. **Initial Screen.**

**See:**[Product Structure Browser](323-product-structure-browser.md)

## Activating the Context Menu

1. Select **(Settings).**
2. The **Product structure** dialog box appears. **Settings.**
3. Select the indicator New **Display version** and **Relationships in context menu**.
4. Choose **Continue**.

The **Product Structure Browser** screen reappears. **Initial Screen.**

## Displaying Dependencies using Context Menus

1. Start the explosion of the product structure.

- On the **Product structure** screen **: <Date of effectivity>** only the object node of the initial object is displayed (for example, material).
- The relationships to other objects are no longer displayed directly on the nodes in the tree structure. Because of this the text lines that described the relationship type (for example, document) no longer appear.

1. You can only see the relationships of an object to other objects after calling the context menu.

- Position the cursor on the icon of the object t, for example, material.
- Depress the right mouse button to call up the context menu.

The entry **Dependencies** appears when dependencies exist from one object to other objects.

1. Display the relationships by expanding the entry **Relationships**.

- The objects are listed that have a relationship to the initial object in the relationship path (such as documents).
- In the screen section **Product structure** the column **Relationships** appears. The display variant is set up so that the relationship type is in the first lost column.
