# Adding Other Objects
Source: https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/1317b7d3a93c4763a041b49532666fd7/1fe7e4535dd4414de10000000a174cb4.html?locale=en-US&version=2025.001

## Purpose

You can also link documents with SAP objects for which no linking is supported in the standard System.

## Prerequisites

In Customizing for the **Document Management**, you must maintain the key fields for the SAP objects that you want to link to document info records, by choosing **Maintain key fields**.

## Process Flow

1. Program **two screens** for the following module pools for the SAP object that is to be linked additionally:

   – SAPLCV00

   – SAPLCVIN

   The process logic must be according to that of screen 0204 in program SAPLCV00 and must not be changed.
2. Create the **function module** OBJECT\_CHECK\_XXXX (XXXX = name of the SAP object).

   If this object can be classified, this function module already exists in the standard system. Otherwise, copy the existing function module OBJECT\_CHECK\_EQUI (linking of equipment) and change it to suit the new object.

## Result

After you have completed the above, documents can be linked with the SAP object that you have added. You define the settings for this in Customizing for Document Management (**see:**[Object Link](61-linking-objects-to-a-document.md) ).
