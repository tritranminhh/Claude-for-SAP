# Executing Digital Signatures: Signature Processes with Signature Strategies
Source: https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/1317b7d3a93c4763a041b49532666fd7/2e83b6535fe6b74ce10000000a174cb4.html?locale=en-US&version=2025.001

## Use

You use this procedure for batch record approval if several individual signatures defined in a signature strategy are required to approve the
record.

> **Note**
>
> If a signature process has already been started by someone else and you want to cancel it for some reason, you can
> withdraw the signatures executed so far and cancel the complete signature process.

## Prerequisites

- A signature strategy has been assigned to the material to which the batch record belongs in your plant (see [Customizing for Material-Specific Overall Profiles](https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/1317b7d3a93c4763a041b49532666fd7/d8b7086c3875490981a810a876f2ab8a.html?locale=en-US&version=2025.001)).
- You have logged on to the system with your own user name. The system sets this name as the signatory name.

  > **Note**
  >
  > If you want to
  > overwrite the signatory user ID, please activate the class-based signature tool framework as described in SAP Note
  > [2868627](https://me.sap.com/notes/2868627).
- You have called the function for approving batch records and are in the dialog box for executing a signature strategy (see
  [Approving Batch Records](https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/1317b7d3a93c4763a041b49532666fd7/7a5abf532e64b44ce10000000a174cb4.html?locale=en-US&version=2025.001)).

  The **Signatures to be executed** section contains an individual signature that may be executed by your
  authorization or user group (see authorization object `C\_SIGN\_BGR` (**Authorization Group for Digital Signatures**) in your authorization
  profile).
- You have not yet executed a signature for this batch record or its current version.

  If the same authorization or user group is used more than once in a signature strategy, the individual signatures must be
  executed by different members of the group.

## Procedure

1. Enter your comment in the text field.
2. Select the individual signature that is assigned to your authorization group in the
   **Signatures to be executed** section.

   - If you use the user signature as your signature method, make sure that the system can access your Personal Security
     Environment (PSE). How you do this, depends on your security product. f you use a smart card reader, for example, insert
     your smart card in the reader.
3. Enter your password and choose
   **Continue**.

   The system checks the following:
   - Whether you are authorized to execute the individual signature
   - Whether your entries match the data in your user master record
   - Whether your entries match the data in your `PSE`(if you use user signatures)
4. Depending on the result of this check, processing is continued as follows:
   - If you do not have the required authorization or your entries are invalid, or if the system cannot access your PSE,
     the system takes you back to the dialog box where you can execute your signature again (steps 2 to 3).

     > **Note**
     >
     > The
     > function is canceled after a certain number of unsuccessful attempts that can be defined specifically for each
     > customer. Your user is locked and you cannot execute another digital signature. If a system signature is used,
     > you are even prevented from logging on to the system again.
   - If your entries are correct, the system takes you back to the batch record.
5. Save the batch record.

If the batch record has the status **Partially archived** (and not **Archived**), further
individual signatures must be executed according to the signature strategy. Notify the person who must execute the next individual
signature. This person must now initiate the following steps:

1. He or she must log on to the system with his or her user name.
2. He or she must call the function for approving batch records (see [Approving Batch Records](https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/1317b7d3a93c4763a041b49532666fd7/7a5abf532e64b44ce10000000a174cb4.html?locale=en-US&version=2025.001)).
3. He or she must carry out this procedure for the next individual signature.

## Result

If a release status of the signature strategy was reached and no further signatures are required, the batch record is assigned the status
**Approved**.

For batches whose material master record specifies that an approved batch record is required
(**Work scheduling** view), you can now do the following:

- Make the usage decision for the incoming inspection lot of the batch.
- Change the batch status from **Restricted** to **Unrestricted**.
