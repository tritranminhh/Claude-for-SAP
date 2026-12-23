# Subscreens for Document Search (Using Link Data)
Source: https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/1317b7d3a93c4763a041b49532666fd7/b1e5e4535dd4414de10000000a174cb4.html?locale=en-US&version=2025.001

## Use

This flow logic is only relevant if you are searching for a document. As the known search data you want to enter data for a SAP object that is integrated in a customer-specific implementation in the document management system.

In this editing process data is transferred between the following subscreens:

- Screen container for the processing of documents

  (subscreen 1500, function group CV130)
- Customer-specific subscreen for maintenance of link data

  > **Note**
  >
  > You can find further information on data transfer between the subscreen container and the customer-specific subscreen under: Screen Containers and Customer-Specific [Subscreens](239-screen-container-and-customer-specific-subscreen.md).

## Screen Layout (PBO)

Screen layout occurs in the processing block **Process Before Output** (PBO), after a screen has been called, but before the display screen is processed.

**PBO Subscreen 1500 in Function Group CV100**

The flow logic for the screen container 1500 (program SAPLCV100) is completely programmed in the SAP system. The customer-specific subscreen is determined using this BAdI interface, in which the link data for the document search is entered.

The instance for implementation is created with filters in PBO module DYN1500\_INIT OUTPUT of the BAdI.The filter type is DOKOB ( **Linked SAP object** ).

The object links that have been read (table DRAD) are transferred in module DYN1500\_SET\_DATA to the user program.

In your enterprise-specific program, the subscreen that you programmed is called. The information must be stored in the implementation for each filter type (object).

**PBO Subscreen in Customer-Specific Programs**

Program in Screen Painter (transaction SE51) the following process logic:

- Get instance for object reference:

**data object type ref to IF\_EX\_DOCUMENT\_OBJ. \*\*\*get instance CALL METHOD CL\_EXITHANDLER=>GET\_INSTANCE\_FOR\_SUBSCREENS        CHANGING         INSTANCE                       = object.**

- Transfer of data from the application page using the method GET\_DATA.
- Format data (table control).

## Screen Processing (PAI)

Screen processing occurs in the processing block **Process After Input** (PAI), after the display of a screen is processed. This processing block calls modules in ABAP programs, and establishes which processing takes place on screen after a user action.

**PAI Subscreen 1500 (Function Group CV100): Transfer of Function Code**

The function code is transferred to the application program. In this position you can determine each function code in the application program by using the method GET\_FUNCTION\_CODE.

In implementation you can transfer and save the function code in the attribute provided for this purpose.

IF\_EX\_DOCUMENT\_OBJ~FUNCTION\_CODE = FUNCTION\_CODE.

Alternatively:

FUNCTION\_CODE = IF\_EX\_DOCUMENT\_OBJ~FUNCTION\_CODE.

**PAI Subscreen in Customer-Specific Programs**

Program in Screen Painter the program for screen processing. The following flow is a suggestion.

- Using the method PUT\_DATA, transfer the data available on the table control.
- Selections must be marked with an ‘X’ in the field TAB\_MARK in the interface table TAB\_DRAD\_WORK.

**PAI Subscreen 1500 in Function Group CV100**

In order to prevent data inconsistencies, the flow logic for screen container 1500 (program SAPLCV100) includes a link data check.

- Transfer the data using method GET\_DATA in module DYN1500\_GET\_DATA.

Old and new data is checked by module CV140\_LINKS\_CHECK.

If an error occurs, a type E (error) message is triggered.

- Call current function in table control in module DYN1500\_SAVE\_EXECUTE.

Before the new link data from the table control for the customer-specific subscreen is saved, an additional confirmation prompt may appear. Here you can also cancel the saving of the link data.

- User:

  Before processing the function code, the method BEFORE\_EXECUTE\_FUNCTION is called. If the indicator **lf\_no\_run** is set, the functions of the application are not run.
- Application:

  - Processing of OK code for the marked entry in transferred table TAB\_DRAD\_WORK.
  - If you double click or choose the function **Display**, the method JUMP\_TO\_SCREEN is called. In this method the goto for each object must be implemented.
