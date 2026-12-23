# Using Additional Filters
Source: https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/1317b7d3a93c4763a041b49532666fd7/b7e5e4535dd4414de10000000a174cb4.html?locale=en-US&version=2025.001

## Purpose

You can create filter for general checks in the standard SAP System. You can use these additional filters to select product data for enterprise-specific checks. You can set up a filter for each object (for example, material or document) which data is read and displayed.

> **Note**
>
> **Example**
> You define a filter that only selects documents that have the name Smith as the author or person responsible.

## Prequisites

The program's interface must be identical to the example program **RCPDMEXTENDEDFILTERTEMPLATE**.

> **Caution**
>
> Do not change the interface of the example program.

## Process Flow

1. Display the source text of the example program **RCPDMEXTENDEDFILTERTEMPLATE**.
2. This program contains a FORM routine for each object. You can take the parameters you require from this routine.

   Verify the interface of the FORM routine that you want to use to execute enterprise-specific filter checks, for example for documents **FORM CHECK\_DOCUMENT**.
3. Create the enterprise-specific filter program in the following steps:

- Copy the source text (source and text elements) of the example program.
- Enter the program name that is located in Customer name space such as **Z\_FILTER\_DOC\_SPECIALIST**.
- Change the name of the FORM routine that you are using for an enterprise-specific check, such as **FORM SPECIALIST\_CHECK\_DOCUMENT**.
- Create the source test for the FORM routine.

> **Note**
>
> **Example**
> You only want documents to be filtered that have the person responsible as Smith:
> **check document\_data-dwnam ne 'MILLER'**

- Enter at the end of the FORM routine whether the object has successfully completed the additional check and you want it to be displayed. Set the parameter **CHECK\_OK** with the following values:

  **X**: Display object.

  Space: Do not display object.

1. Edit the filter you want to use to select enterprise-specific product data.

   - Expand the tree structure of the object that you want to use the special check with.
   - Double-click on the structure entry **additional filter** and the dialog box **additional filter** appears.
   - Enter the name of the program and the FORM routine for the check.

   > **Note**
   >
   > **Example**
   > Program name: **Z\_FILTER\_DOC\_SPECIALIST**
   > FORM routine: **SPECIALIST\_CHECK\_DOCUMENT**
2. Save the filter setting.
3. Activate the enterprise-specific filter.

## Result

The system runs a filter check all the way to the deepest explosion level when you start an explosion. On product data is returned that meets the criteria of the general and enterprise-specific filter checks.
