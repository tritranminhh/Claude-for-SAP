# Implementation Interface
Source: https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/1317b7d3a93c4763a041b49532666fd7/a6e6e4535dd4414de10000000a174cb4.html?locale=en-US&version=2025.001

You define the interface for the integration of new object links in BAdI **DOCUMENT\_OBJ**. For further information see the BAdI builder; call under **Tools** → **ABAP Workbench** → **Utilities** → **Business Add-Ins** → **Definition** (transaction SE18). Enter **DOCUMENT\_OBJ****(interface for connection of object links – document)** as the name of the definition.

**Methods and Parameters**

The following overview contains all the methods and the corresponding parameters that you can process in implementation with reference to the BAdI **DOCUMENT\_OBJ**.

|  |  |  |
| --- | --- | --- |
| **Method** | **Parameter** | **Use** |
| GET\_FUNCTION\_CODE | **Gets function code** | |
| FUNCTION\_CODE | Transfers function code |
| FLT\_VAL | Filters each implementation |
| PUT\_FUNCTION\_CODE |  | Writes the function code |
| FUNCTION\_CODE | Transfers function code |
| FLT\_VAL | Filters each implementation |
| GET\_DATA | **Gets application data** | |
| TABLE\_DRAD\_WORK | Work area: transfer of document data. This table contains data that is to be processed by the application program.  StructureDMS\_TBL\_DRAD\_BADI\_WORK |
| TABLE\_DRAD\_DB | Data that has been read from the database. This may not be changed. |
| FLT\_VAL | Filters each implementation |
| ACTIVITY | 3=Display, 2=Change, 1=Create |
| DRAW | Document key |
| PUT\_DATA | **Writes application data** | |
| TABLE\_DRAD\_WORK | Work area: transfer of document data. This table contains data that is to be processed by the application program.  StructureDMS\_TBL\_DRAD\_BADI\_WORK |
| TABLE\_DRAD\_DB | Data that has been read from the database. This may not be changed. |
| FLT\_VAL | Filters each implementation |
| ACTIVITY | 3=Display, 2=Change, 1=Create |
| DRAW | Contains the document key |
| OBJECT\_CHECK | **Replaces function module****object\_check\_[object]** | |
| FLT\_VAL | Filters each implementation |
| LS\_OBTAB | Transfers object |
| RUN\_NO\_ACTION | X  Suppresses further checks  Use under exceptional circumstances, for example, if an object can not be found.Parameter LS\_OBTAB |
| OBJECT\_NOT\_FOUND |  |
| JUMP\_TO\_SCREEN | **Jumps to object** | |
|  | FLT\_VAL | Filters each implementation |
|  | RUN\_NO\_ACTION | X  Suppresses further functions.  Use under normal circumstances. |
| BEFORE\_EXECUTE\_FUNCTION |  | |
|  | FLT\_VAL | Filters each implementation |
|  | RUN\_NO\_ACTION | X  Suppresses further checks.  Use only under exceptional circumstances. |
|  | FUNCTION\_CODE | Transfers function code |
|  | SEARCH\_MODE | Is set if you call from transaction CV04N. |

**Structure DMS\_TBL\_DRAD\_BADI\_WORK**

This structure contains fields for informational purposes, as well as for controlling the communication between [Screen Container 1500](239-screen-container-and-customer-specific-subscreen.md) and the customer-specific subscreen.

**Fields for Informational Purposes**

|  |  |
| --- | --- |
| **Field** | **Use** |
| Fields for structure DRAD | Fields of the table contain information about links (document-object) |
| SET\_TYPE | Value 1:  Prevents deletion of link |
| SET\_TEXT | Value X:  Makes long text for link available |
| SET\_AUTH | This field contains the report of the authorization check for object C\_DRAD\_OBJ.  gf\_auth+0(1) = X (no authorization to be created)  gf\_auth+3(1) = X (no authorization to be deleted)  gf\_auth+1(1) = X (no authorization to be changed) |
| SET\_CLASS | Value X:  Makes class entry for link available |

**Field for Communication**

This structure contains the field that controls the communication between the subscreen (customer program) and the document processing program (`S/4HANA`).

The subscreen contains a table control that can be used to process the object link data. The functions that are used to process the object link data are part of the program for [Screen Container 1500](239-screen-container-and-customer-specific-subscreen.md). This field contains information about which link records are processed with the chosen function.

|  |  |
| --- | --- |
| **Field** | **Use** |
| TAB\_MARK | Value:  Each line in the table control is selected |
