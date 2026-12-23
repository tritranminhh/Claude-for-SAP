# Extending the Communication Structure
Source: https://help.sap.com/docs/ABAP_PLATFORM_NEW/a602ff71a47c441bb3000504ec938fea/4f30ec41846c18cae10000000a42189e.html?locale=en-US&version=202510.001

## Prerequisites

You know which elements in the task container hold the data that is needed for the analysis, and you know the data elements that are referred to by these container elements.

## Procedure



1. Go to the area menu of the WIS and choose **Environment** → **Enhancements** → **Append Structure**.

   The structure name `MCWF_TRANS` is set as a default.
2. Extend the structure with an append structure. This technique allows you to make customer enhancements to SAP data structures, without modifying the SAP structure.
3. Choose **GoTo** → **Append Structures**.
4. Give the append structure a name of your choice.
5. Create new fields in the append structure. Specify those data elements as a reference that you determined earlier for the container elements.
6. Generate the append structure.

   > **Note**
   >
   > You can find an example of an append structure in the include `MCWF_TEMPL` of the structure `MCWF_TRANS`.
