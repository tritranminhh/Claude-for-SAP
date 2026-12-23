# List of SAP Fields
Source: https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/1317b7d3a93c4763a041b49532666fd7/dbe5e4535dd4414de10000000a174cb4.html?locale=en-US&version=2025.001

The individual fields of the of three data groups that support transfer. You enter these fields using the placeholder <field> in the character sequence of a link.

**See:**
[Creating Links for SAP Fields](121-creating-links-for-sap-fields.md)

## Transfer of General Document Data

Table DRAW

|  |  |
| --- | --- |
| **Field name** | **Technical Name** |
| Document number  Document Type  Document version  Document part  Person responsible  Document status  Laboratory/office  Change numbers  Plant  Deletion indicator  CAD indicator | Document.DRAW.DOKNR  Document.DRAW.DOKAR  Document.DRAW.DOKVR  Document.DRAW.DOKTL  Document.DRAW.DWNAM  Document.DRAW.DOKST  Document.DRAW.LABOR  Document.DRAW.AENNR  Document.DRAW.WERKA  Document.DRAW.LOEDK  Document.DRAW.CADKZ |
| Do c ument number of the superior document | Document.DRAW.PRENR |
| Document version of the superior document | Document.DRAW.PREVR |
| Document part of the superior document | Document.DRAW.PRETL |
| Document type of the superior document | Document.DRAW.PREAR |
| Authorization group  Customer specific reserve field 1  Customer specific reserve field 2  Customer specific reserve field 3  Customer specific reserve field 4  Output date: | Document.DRAW.BEGRU  Document.DRAW.RES1  Document.DRAW.RES2  Document.DRAW.RES3  Document.DRAW.RES4  Document.DRAW.ADATUM |
| Document number of the templates | Document.DRAW.DOKNR\_VL |
| Document part if the template | Document.DRAW.DOKTL\_VL |

**Table TDWST**

|  |  |
| --- | --- |
| **Field name** | **Technical Name** |
| Language-dependent status | Document.TDWST. STABK |
| Description of the document status in the logon language | Document.TDWST.DOSTX |

**Table AENR**

|  |  |
| --- | --- |
| **Field name** | **Technical Name** |
| Effectivity date for the change number: | Document.AENR.DATUV |

## Transfer of Short Texts from the Table DRAT

|  |  |
| --- | --- |
| **Field name** | **Technical Name** |
| Short text in the standard/logon language | Document.DRAT.DKTXT |

## Transfer of Class Data

|  |  |
| --- | --- |
| **Field name** | **Technical Name** |
| Language-dependent characteristic value | Char\_Value.DRAW.<classtype>.<characteristic>.<n>  **Place holder meaning:**   - <classtype >   Place holder for the class type  Example: 017 as a class type for documents  All characteristics of the classes entered are transferred.   - <characteristic>   Place holder for the characteristic name  You can see the characteristic name bye displaying the class (transaction code CL03) and selecting "Characteristics". The characteristic names are in the column with the header "Characteristic".   - <n>   Place holder for a number that numbers the characteristic value (multi-value characteristics possible)  Example: Char\_Value.DRAW.017.IB\_TARGET.1 |
| Description of the characteristic value in the logon language | Descr\_Cval.<objecttype>.<classtype>.<characteristic>.<n>  Example: Descr\_Cval.DRAW.017.IB\_TARGET.1 |
