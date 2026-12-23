# Defining the Logical Key as a Structure in the ABAP Dictionary
Source: https://help.sap.com/docs/ABAP_PLATFORM_NEW/a602ff71a47c441bb3000504ec938fea/951e22a6e4f64071994709beaac14999.html?locale=en-US&version=202510.001

You have to create a structure in the ABAP Dictionary that reflects the logical key of
the business object (BO). The logical key is used to create object instances. Moreover, the
logical key is available in the object program as a private attribute.

## Context

The names of the fields should be identical to the field names that were used in the original
`OBJECT-KEY` variable in the former version of the BO. The
logical key is subject to the same restrictions as the object key (only
character-like fields). The length can be up to 1000 characters.

## Procedure

1. Create the structure of the logical key.

   > **Note**
   >
   > **Example**Existing coding in the old object program:
   > > **Note**
   > >
   > > **Sample Code**
   > > ```
   > > begin of key,
   > > material like zmaterials-matnr,
   > > valuationarea like zmaterials-bwkey,
   > > valuationtype like zmaterials-bwtar,
   > > end of key,
   > > ```
   > New structure to be created:
   > ![Example of structure to be created for using the logical key](images/424-defining-the-logical-key-as-a-structure-in-the-abap-dictiona-img1.png "Example of structure to be created for using the logical key")Example of structure to be created for using the logical key
2. Define a mapping table.

   > **Note**
   >
   > **Example**![Example of mapping table to be defined](images/424-defining-the-logical-key-as-a-structure-in-the-abap-dictiona-img2.png "Example of mapping table to be defined")Example of mapping table to be defined

## Results

You can now implement the mapping algorithm for mapping the GUIDs to logical keys.
The structure is used to provide the logical key in the object program.
