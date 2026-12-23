# Document Type
Source: https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/1317b7d3a93c4763a041b49532666fd7/8118c65375b31e4be10000000a174cb4.html?locale=en-US&version=2025.001

## Definition

The document type is used to categorize documents according to their distinguishing features and the organizational procedures that result from them. The description of the document type is language-dependent.

## Use

It has important control functions in document management and is used, for example, to control the processing flow via a status network.

## Structure

The **document type** is an alphanumeric field in which you can enter up to three characters.

The following overview shows some examples for documents of the same and of different document types.

|  |  |  |  |
| --- | --- | --- | --- |
| **Documents** | **Document Type** | **Document part** | **Version** |
| DOC-01-AA | DRW | 000 | 01 |
| DOC-01-AA | DRW | 000 | 02 |
| DOC-02 | L11 | 000 | 00 |
| DOC-03 | L11 | 000 | 00 |

## Integration

In Customizing for the **Document Management,** you can define document
types for **Document Management** → **Document Management System** → **Define Document Types**. Examples for document types are **Bank Account Document**, **Drawing**, **Layout
Document**, templates, and others.

For example, the following control aspects are supported by the document types:

- Type of number assignment and number range
- Version increment
- Field selection
- Additional fields
- Status processing
- Storage in Knowledge Provider
- Transport of original application files using ALE

**Internal Document Types**

In the standard system, the following document types are defined and are used in various applications:

- Print list (D01)
- Batch record (EBR)

- Quality agreement (Q01)

- Technical delivery conditions (Q02)

Since these document types are used internally, you cannot change or delete their settings in
Customizing for the Document Management.
