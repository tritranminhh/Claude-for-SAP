# Screen: Recipient Lists (EXIT_SAPLCVV1_002)
Source: https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/1317b7d3a93c4763a041b49532666fd7/46e6e4535dd4414de10000000a174cb4.html?locale=en-US&version=2025.001

## Definition

Function module that is called by customer exit CVDI0002 **after** the data for recipient list screen (screen 100, program **SAPLCVV1** ) has been read.

## Use

Depending on the function (i\_function) called, documents, recipients, or general data is determined. You can change this data in the include program. The modified data is then displayed on screen 100 (program **SAPLCVV1** ).

If you change recipient data, for example, the changes must also be made in the following tables:

- Table T\_DRZA (document recipient relation)
- Table T\_REC (to display the change in the table control)

## Structure

The interface is structured as follows:

**Parameters that can be processed in the Function Module**

|  |  |  |  |  |
| --- | --- | --- | --- | --- |
|  | **Parameter** | **Parameter**  value | **Direction** | **Description** |
| exporting | e\_return | 0  <>0 |  | OK  Error |
| importing | i\_function  i\_ass\_id  i\_ref\_ass\_id | CR  CH  DI  RD  DR  SC  SW  SN  SR  ST  RE  RP | → | Create recipient list  Change recipient list  Display recipient list  Display all recipients  of a document  Display all documents sent to a recipient  Display  Start distribution with  Recipient Lists  Start distribution with dialog  Start distribution without dialog  Start distribution without reading existing  recipient list  Start distribution with  standard recipient list  Restart distribution with dialog  Restart distribution of a package  with dialog  Number of the recipient list  Number of the template for  Recipient Lists |

Tables Whose Fields can be Processed in the Function Module

|  |  |
| --- | --- |
| **Table** | **Description** |
| T\_DRZA | As database structure CVIDRZA (document/recipient relation) |
| T\_DOC | As database structure CVIDOC\_TAB (documents displayed in the table control) |
| T\_REC | As database structure CVIREC\_TAB (recipients displayed in the table control) |
| T\_IMP\_OBJ | As database structure CVDIOBJ (table with selected document that was used to start the function) |
| T\_TEXT | As database structure CVITEXT (language-dependent description of the recipient list) - for recipient list functions only |

## Integration

You can enter your company-specific programming logic in the source code of include program zxcvv1u02.
