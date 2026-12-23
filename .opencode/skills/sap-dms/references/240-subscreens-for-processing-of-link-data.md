# Subscreens for Processing of Link Data
Source: https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/1317b7d3a93c4763a041b49532666fd7/54e8e4535dd4414de10000000a174cb4.html?locale=en-US&version=2025.001

## Use

This flow logic is only relevant to the following processing situations: you are editing a document (create, change or display) and want to link this document with another SAP object.

In this editing process data is transferred between the following subscreens:

- Screen container for the processing of documents

  (subscreen 1500, function group CV130)
- Customer-specific subscreen for maintenance of link data

  > **Note**
  >
  > You can find further information on data transfer between the subscreen container and the customer-specific subscreen under: Screen Containers and Customer-Specific [Subscreens](239-screen-container-and-customer-specific-subscreen.md).

## Screen Layout (PBO)

Screen layout occurs in the processing block **Process Before Output** (PBO), after a screen has been called, but before the display screen is processed.

**PBO Subscreen 1500 in Function Group CV130**

The flow logic for the screen container 1500 (program SAPLCV130) is completely programmed in the SAP system. The customer-specific subscreen for the maintenance of object links is determined dynamically using the BAdI interface.

The instance for implementation is created with filters in PBO module DYN1500\_INIT OUTPUT of the BAdI.The filter type is DOKOB ( **Linked SAP object** ).

The object links that have been read (table DRAD) are transferred in module DYN1500\_SET\_DATA to the user program. The information, which tells you the subscreen that is called for the maintenance of link data, contains the implementation that you created for each filter type (object type).

**PBO Subscreen in Customer-Specific Programs**

Program in Screen Painter (transaction SE51) the following process logic:

- Get instance for object reference:

**data object type ref to IF\_EX\_DOCUMENT\_OBJ. \*\*\*get instance CALL METHOD CL\_EXITHANDLER=>GET\_INSTANCE\_FOR\_SUBSCREENS        CHANGING         INSTANCE                       = object.**

- Transfer of data from the application page using the method GET\_DATA.
- Format data as table control.

## Screen Processing (PAI)

Screen processing occurs in the processing block **Process After Input** (PAI), after the display of a screen is processed. This processing block calls modules in ABAP programs, and establishes which processing takes place on screen after a user action.

**PAI Subscreen 1500 (Function Group CV130): Transfer of Function Code**

The function code is transferred to the application program. In this position you can determine each function code in the application program by using the method GET\_FUNCTION\_CODE.

In implementation you can transfer and save the function code in the attribute provided for this purpose.

IF\_EX\_DOCUMENT\_OBJ~FUNCTION\_CODE = FUNCTION\_CODE.

Alternatively:

FUNCTION\_CODE = IF\_EX\_DOCUMENT\_OBJ~FUNCTION\_CODE.

**PAI Subscreen in Customer-Specific Programs**

Program in Screen Painter the program for screen processing. The following flow is a suggestion.

- Using the method PUT\_DATA, transfer the data available on the table control.

  The selections must be marked with an ‘X’ in the field TAB\_MARK in the interface table TAB\_DRAD\_WORK.
- For the input check (field instruction) in the table control, you can use the following module: `cv140_links_check`.

**CALL FUNCTION 'CV140\_LINKS\_CHECK'              EXPORTING: pf\_check\_exist      = space                         pf\_check\_authority = 'X'                         pf\_check\_enq        = 'X'                         pf\_check\_1\_n        = ''                        pf\_dokob            = 'X'                         pf\_dokst            = gs\_draw\_SAVE-dokst                         PF\_TYPE\_CHECK       = 'D'              TABLES:     pt\_check\_links      = lt\_check\_drad              EXCEPTIONS: found\_error         = 1                         OTHERS              = 2.         IF sy-subrc <> 0.           LOOP AT lt\_check\_drad WHERE check\_flag CA 'X'.             EXIT.           ENDLOOP.           CASE sy-fdpos.             WHEN '0'.               MESSAGE e284(26) WITH lt\_check\_drad-dokob               RAISING error.             WHEN '1'.               MESSAGE e285(26) WITH lt\_check\_drad-dokob               RAISING error.             WHEN '2'. MESSAGE e286(26) WITH lt\_check\_drad-dokob               RAISING error.             WHEN '3'.               MESSAGE e287(26) WITH lt\_check\_drad-dokob               RAISING error.             WHEN '4'.               MESSAGE e288(26) WITH lt\_check\_drad-dokob               lt\_check\_drad-dokar               RAISING error.           ENDCASE.        endif.**

**PAI Subscreen 1500 in Function Group CV130**

In order to prevent data inconsistencies, the flow logic for screen container 1500 (program SAPLCV130) includes a link data check.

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
