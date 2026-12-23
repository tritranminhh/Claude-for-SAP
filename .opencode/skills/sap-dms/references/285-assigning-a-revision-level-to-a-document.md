# Assigning a Revision Level to a Document
Source: https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/1317b7d3a93c4763a041b49532666fd7/f7e7e4535dd4414de10000000a174cb4.html?locale=en-US&version=2025.001

## Prerequisites

You are processing the document with reference to a **change number**. A status that has the release indicator set for it is defined in the status network for the document type.

**See:**[Revision Level Assignment](284-revision-level-assignment.md)

## Procedure

1. Ensure that a change number has been entered for the document.
2. Allocate a document status that has the released indicator set for it.
3. The further processing flow depends on the status network you have defined for the document type. For example:

   – You may see the **Log Field** dialog box, which prompts you to make an entry.

   – The document status that is interpreted as released may have the **Locked** or **Original in work** status type. In this case, the system tells you that you can no longer enter data in some of the fields. Only some of the functions can still be used, for example changing the status.
4. The system assigns a revision level and checks:
5. – The revision levels that have already been assigned to a document version

   – The revision level that must be assigned next from the defined sequence.

   The control data settings in Customizing determine how the revision level is assigned:

   – If external assignment is defined, you see the next available revision level as a default value. You can overwrite this with any value.

   – If internal assignment is defined, you see a dialog box that tells you which revision level is assigned to this version.
6. Save your document.

## Result

A revision level always identifies a version uniquely because you can process a version with reference to **one** change number only.
