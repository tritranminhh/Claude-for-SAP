# Example: Connection of an Object and Implementation
Source: https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/1317b7d3a93c4763a041b49532666fd7/b4e8e4535dd4414de10000000a174cb4.html?locale=en-US&version=2025.001

## Connection of an Object

The function group **CV130****(Object Link Document -> Object)** contains the screen **1501**. This screen contains all functions; exceptions are the object text and the value assignment display. You can use this screen as a template for its own object connection (for example, DMS\_TEST **Test Object).**

**Prerequisites**

You need to do the following in Customizing for **Document Management:**

- Maintain Key Fields

In the field **Table** enter the object **DMS\_TEST**. You do **not** need to make any other settings.

- **Maintain Screen for Object Link**

For this example you need to enter the following data:

**Object****DMS\_TEST**

**Object desc.****Test Object**

**Screen (Screen number)****500**

- **Define Object Links for Document Type**

Enter the object link for the document type that you want to link with the object **DMS\_TEST**.

You make these settings under **Control Data** → **Define Document Types** → **Maintain Object Link Descriptions****and****Define Object Links.**

## Implementation

Implement the program to process the subscreen with reference to BAdI definition DOCUMENT\_OBJ. Use the following function: **Tools** → **ABAP Workbench** → **Utilities** → **Business Add-Ins** → **Implementation** (Transaction SE19).

- Enter the **Filter Value** DMS\_TEST.
- Enter the following data on the **Subscreen** tab page:

Program SAPLCV100; Screen 1501 (Find Document)

Program SAPLCV130; Screen 1501 (Edit Object Link)

- Enter the following data on the **Interface** tab page:

GET\_DATA

TABLE\_DRAD\_WORK[] = IF\_EX\_DOCUMENT\_OBJ~TABLE\_DRAD\_WORK[].

activity = IF\_EX\_DOCUMENT\_OBJ~activity.

PUT\_DATA

IF\_EX\_DOCUMENT\_OBJ~TABLE\_DRAD\_WORK[] = TABLE\_DRAD\_WORK[].

IF\_EX\_DOCUMENT\_OBJ~TABLE\_DRAD\_DB[] = TABLE\_DRAD\_DB[].

IF\_EX\_DOCUMENT\_OBJ~ACTIVITY = ACTIVITY.

IF\_EX\_DOCUMENT\_OBJ~DRAW = DRAW.

OBJECT\_CHECK

RUN\_NO\_ACTION = X.

JUMP\_TO\_SCREEN

call transaction MM02.

run\_no\_action = X.

You can find further information on BAdI implementation under: [Implementation Interface](244-implementation-interface.md).
