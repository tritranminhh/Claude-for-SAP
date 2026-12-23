# Reading and Transferring PBO Data
Source: https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/1317b7d3a93c4763a041b49532666fd7/45e8e4535dd4414de10000000a174cb4.html?locale=en-US&version=2025.001

## Application

You can read and transfer data with the following applications:

|  |  |
| --- | --- |
| **Transaction Code** | **Description** |
| CV01N | **Creates document** |
| CV02N | **Changes document** |
| CV03N | **Displays document** |
| CV04N | **Finds document** |

Using the method PUT\_DATA you can transfer the data to the subscreen. You need to include the names for each program and subscreen in the implementation for the BAdI.

You can find further information on these methods and the corresponding parameters under: [Implementation Interface](244-implementation-interface.md).

You can find further information on data transfer between the subscreen container and the customer-specific subscreen under: Screen Containers and Customer-Specific [Subscreens](239-screen-container-and-customer-specific-subscreen.md).

## Application Program for Subscreen

When programming the application program, consider the following:

- The application program must create a reference to the instance of the BAdI object:

data object type ref to IF\_EX\_DOCUMENT\_OBJ.

- You can access the object via the class method:

CALL METHOD CL\_EXITHANDLER=>GET\_INSTANCE\_FOR\_SUBSCREENS

- The application program can determine the interface data with the method GET\_DATA.

## Implementation

Write the data in the class attribute. You denote the class attributes using the same methods as with interface parameters: PUT\_DATA and GET\_DATA.

Create the following source text:

put\_data:

**IF\_EX\_DOCUMENT\_OBJ~TABLE\_DRAD\_WORK[] = TABLE\_DRAD\_WORK[].**

IF\_EX\_DOCUMENT\_OBJ~TABLE\_DRAD\_DB[] = TABLE\_DRAD\_DB[].

IF\_EX\_DOCUMENT\_OBJ~ACTIVITY = ACTIVITY.

IF\_EX\_DOCUMENT\_OBJ~DRAW = DRAW.

get\_data:

**TABLE\_DRAD\_WORK[] = IF\_EX\_DOCUMENT\_OBJ~TABLE\_DRAD\_WORK[].**
