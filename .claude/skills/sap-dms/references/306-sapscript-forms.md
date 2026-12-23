# SAPscript Forms
Source: https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/1317b7d3a93c4763a041b49532666fd7/28e6e4535dd4414de10000000a174cb4.html?locale=en-US&version=2025.001

## Use

You need SAPscript forms when you send a distribution package.

- Cover sheet

The recipients receive an SAP mail via SAPoffice. This mail contains distribution information. The SAP mail is generated for every distribution type by a SAPscript form that is denoted as a cover sheet.

In the standard system, there are the following forms for the different distribution types:

- DDS\_COVER\_PAGE
- DDS\_COVER\_ITS
- DDS\_COVER\_PLO
- DDS\_COVER\_ORI
- DDS\_COVER\_HTP

- Confirmation of receipt

The confirmation of receipt contains information telling the recipient who he/she has to confirm receipt of the document with (distribution point address).

In the standard system, there is the form DDS\_RECEIPT for this purpose.

## Integration

The function module CVV4\_GENERATE\_FORMULAR at run-time generates the SAPscript forms. Each form for document distribution is divided into four areas that are denoted as page windows:

- HEADER

- ADDRESS

- ORDER

- MAIN

The function module calls these windows in a predefined sequence. Language-dependent text elements are called in these windows. The fields are called with different structures. Their data is determined at run-time.

## Structure

The following overview shows the text elements of the individual page windows:

**HEADER**

|  |  |
| --- | --- |
| **Text element** | **Structures** |
| HEADER | None |

**ADDRESS**

|  |  |
| --- | --- |
| **Text element** | **Structures** |
| ADDRESS | ADRS\_REC  (DB structure: ADRS\_PRINT - recipient’s address in a prepared form)  ADRS\_WA  (DB structure: ADDR3\_VAL - return structure for recipient’s address)  ADRS\_DIS  (DB structure: ADRS\_PRINT - distribution point address in a prepared form)  ADRS\_DIS\_WA  (DB structure: ADDR3-VAL - return structure for distribution point address) |

**ORDER**

|  |  |
| --- | --- |
| **Text element** | **Structures** |
| ORDER | DRZO (DB structure: DRZO - distribution order)  DRZOI (DB structure: DRZOI - initial order)  DRZOP (DB structure: DRZOP - distribution package)  TDICT (DB structure: TDICT - distribution types) |

**MAIN**

|  |  |
| --- | --- |
| **Text element** | **Structures** |
| CHARACTERISTICS  (classification data of the initial order) | CHARACT ( database structure CVI - characteristic) |
| DESCRIPTION | DESCRIPT (short text, maximum four lines) |
| HEADER | None (title and text) |
| DOCUMENTS  (called for every document) | DRZOC (DB structure: DRZOC - part order)  DRZOI (DB structure: DRZOI - initial order)  DRZO (DB structure: DRZO - distribution order)  DRAW\_STR (DB structure: DRAW - document info record)  DRAT (DB structure: DRAT - document texts) |
| ORIGINALS  (called for every original application file) | DRZOF (DB structure: DRZOF - original files of a part order)  URL\_PARAM1 (field - file name)  URL\_PARAM2 (field - part order ID)  URL\_PARAM3 (field - workstation application) |
| DOL\_CHARACTERISTICS  (called for every document) | DOC\_CHARACT (DB structure: CVI-CHARACTERISTICS) |
