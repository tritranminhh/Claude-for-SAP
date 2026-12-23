# Document Number
Source: https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/1317b7d3a93c4763a041b49532666fd7/83e8e4535dd4414de10000000a174cb4.html?locale=en-US&version=2025.001

## Definition

The document number, or in short, **document**, identifies a document as the main part of a document key.

## Structure

This is an alphanumeric field in which you can enter up to 25 characters.

The following overview shows some examples for documents.

|  |  |  |  |
| --- | --- | --- | --- |
| **Document** | **Document Type** | **Document Part** | **Version** |
| DOC-01-AA | DRW | 000 | 01 |
| DOC-01-AA | DRW | 000 | 02 |
| DOC-02-AA | DRW | 000 | 01 |
| DOC-01-AA | L01 | 000 | 01 |
| DOC-01-AA | L01 | 000 | 02 |

## Integration

In Customizing for **Document Management**, you can define how numbers are assigned by choosing **Define document types**.

For example, you can make the following settings for number assignment:

- Type of number assignment (such as internal and external assignment)

  See [Internal Number Assignment](30-internal-number-assignment.md) and [Mixed Number Assignment](31-mixed-number-assignment.md)
- Number ranges for internal and external number assignment
- Enter the program for the number assignment

  In the standard system, number assignment is controlled by the **MCDOKZNR** program. The MCDOKZNR program contains the GET\_NUMBER routine. In accordance with the document type, this routine allows you to define any part of the document number yourself.

**Specifications for Number Assignment**

There is a system check for special characters in the document number.

The following three special characters are **not** supported:

"& ", "**\***" and "**,**".

The special character “**\***” at the beginning of the field has a specific meaning (internal number assignment).
