# Changing the Key of the Business Object Type
Source: https://help.sap.com/docs/ABAP_PLATFORM_NEW/a602ff71a47c441bb3000504ec938fea/ef2275ad1ded44a1a3169920472f7f00.html?locale=en-US&version=202510.001

You have to change the key of the business objects (BO) to reflect the key field of the
mapping table, the Globally Unique Identifier (GUID).

## Prerequisites

The status of the BO has to be set to “Implemented” since you cannot change the key of
released BOs.

## Procedure

1. Delete the current object key.
2. Create a key with a single field that refers to the GUID in the mapping
   table.

   > **Note**
   >
   > **Example**![Example of a key field that refers to the mapping table](images/425-changing-the-key-of-the-business-object-type-img1.png "Example of a key field that refers to the mapping table")Example of a key field that refers to the mapping table

   The key change also changes the declaration of the `OBJECT-KEY` variable:

   > **Note**
   >
   > **Sample Code**
   > ```
   > begin of key,
   > guid16 like zmap_matnr-id,
   > end of key,
   > ```

## Results

As a consequence, this change normally introduces syntax errors since the former
references to the `key-fields` are no longer valid.

In order to rectify this, access the logical key by adapting the program coding.
