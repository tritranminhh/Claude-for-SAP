# Scheduling Jobs
Source: https://help.sap.com/docs/ABAP_PLATFORM_NEW/a602ff71a47c441bb3000504ec938fea/4f30ec08846c18cae10000000a42189e.html?locale=en-US&version=202510.001

## Prerequisites

You have created a variant of the report program
**RMCADATA** that uses dynamic date calculation to specify an analysis period.

## Procedure

Carry out the following steps in the
**Computing Center Management System (CCMS)**.

1. Define a job with the job class A.
2. Create a step in which the variant you have defined for the ABAP program RMCADATA is executed.
3. Schedule the job periodically. Specify the length of the period so that it matches the analysis period set by the variant.

   > **Note**
   >
   > **Example**
   > - You have defined the variant so that the analysis period is the current date. Schedule the job
   > **daily** with the start time 23.45:00.
   > - You have defined the variant so that the analysis period lasts from five days ago until the current date. Schedule the job every five days with the start time 23.45:00.
