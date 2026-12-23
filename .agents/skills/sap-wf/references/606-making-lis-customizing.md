# Making LIS Customizing
Source: https://help.sap.com/docs/ABAP_PLATFORM_NEW/a602ff71a47c441bb3000504ec938fea/4f30ecab846c18cae10000000a42189e.html?locale=en-US&version=202510.001

## Procedure

1. Decide which of your fields are **Characteristics** and which are **Key figures**, according to the LIS. Create appropriate **Field Catalogs**.

   The corresponding application for workflow is 20.
2. Define information structures. You can combine SAP fields and customer fields in almost any way that you want.

   The fewer fields, the more summarized the data on the database, but the fewer the drilldown options in an analysis.
3. Generate the information structures.

   Determine the update rules for each of your information structures. The update group is 000100. Stick to the system's proposals.
4. Generate and activate the rules.

   You can find an entry for each of your information structures by going to the **Area Menu** of the WIS and choosing **Standard Analyses** → **User-Def. Analysis**. Choose an entry to generate and start a standard analysis for each information structure.
