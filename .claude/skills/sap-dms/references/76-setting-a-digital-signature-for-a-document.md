# Setting a Digital Signature for a Document
Source: https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/1317b7d3a93c4763a041b49532666fd7/db6ad75299e64a4ee10000000a423f68.html?locale=en-US&version=2025.001

## Prerequisites

Before you can set a digital signature, you must define the relevant settings in Customizing and store the original application files in the secure storage area.

**See also:**

[Approval Using Digital Signatures](75-approval-using-digital-signatures.md)

## Procedure

1. Choose
   **Document** → **Change**.

   Enter the necessary data, and confirm your entries.

   You see the
   **Change document:**Basic Data
2. On the
   **Document data** tab page set the status that requires a digital signature. When you confirm your entry, the system informs you that a digital signature is required.
3. Choose
   **Digital signature**.

   The
   **Digital Signature**dialog box appears.

   More information can be found under
   [Executing Signature Strategies](77-executing-digital-signatures-signature-processes-with-signat.md).

## Results

The digital signature is set once the approval procedure has been completed. Only certain changes, such as the deletion flag, can be made to the document.

The following information on the digital signature can be displayed while you are processing a document (
**Basic Data** screen):

- Signature sequence or release statuses for the signature strategy (
  **Environment** → **Digital signatures**).
- Processing status of the original application files when the digital signature was entered (
  **Extras** → **Status log**).
