# Determine Original Application File (EXIT_SAPLCVV1_003)
Source: https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/1317b7d3a93c4763a041b49532666fd7/49e6e4535dd4414de10000000a174cb4.html?locale=en-US&version=2025.001

## Definition

Function module that is called by customer exit CVDI0003 to determine the original application file that is to be sent.

## Use

If the file is to be distributed manually (in dialog mode), this value is a default value and can be overwritten.

## Structure

The interface is structured as follows:

**Parameters that can be processed in the Function Module**

|  |  |  |  |  |
| --- | --- | --- | --- | --- |
|  | **Parameter** | **Parameter**  value | **Direction** | **Description** |
| exporting | e\_return | 0  <>0 |  | OK  Error |
| importing | i\_function  i\_objkey  i\_context | CR  CH  DI  RD  DR  SC  SW  SN  SR  ST  RE  RP | → | Create recipient list  Change recipient list  Display recipient list  Display all recipients  of a document  Display all documents sent to a recipient.  Start distribution with  Recipient Lists  Start distribution with dialog  Start distribution without dialog  Start distribution without reading existing  recipient list  Start distribution with  standard recipient list  Restart distribution with dialog  Restart distribution of a package  with dialog  Document key as key in  the form of document type, document  number, version, part document  For example:  DRWAH01…………………01000  Context |
| changing | c\_original |  | → | Determined original application file 1,2 or A  (for 1 and 2) |

## Integration

You can enter your company-specific programming logic in the source code of include program zxcvv1u03.
