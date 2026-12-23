# Batch Job for Conversion
Source: https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/1317b7d3a93c4763a041b49532666fd7/15224c2b5d754f5e949e27df1ab4fa2c.html?locale=en-US&version=2025.001

## Use

You use this report to trigger the conversion of the registered objects that are registered for conversion. This report can also be scheduled as a batch job to run periodically for conversion.

## Prerequisites

You have made the settings in Customizing for **BAdI: Batch Job for Starting Conversion of Registered Files** under **Cross-Application Components** -> **Document Management** -> **Conversion of Original
Application Files** -> **Visual Enterprise Generator**.

## Activities

1. Depending on the application area to which the registered documents belong, enter the application area in the **Application Type** field.

   You can trigger only one conversion cycle for a particular application area at a time.
2. Specify the maximum number of registered documents that you want to convert during a batch job run in the **Total No. of Jobs** field.
3. Specify the number of registered documents that should be converted during a conversion step in the **Jobs per Block** field.

   The registered documents are converted in multiple steps, where each time the system picks up the number of
   documents you specify in the **Jobs per Block** field. This is done until the total number of jobs specified in the **Total No. of Jobs** field are selected for conversion.
4. The system logs the status messages of the converted files in the **Analyse Application Log** (transaction code **SLG1**).
