# Document Registration for Conversion
Source: https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/1317b7d3a93c4763a041b49532666fd7/3ec69d98656c4ea09fda20a6503838c9.html?locale=en-US&version=2025.001

## Use

You use this report to register single or multiple documents for conversion.

## Prerequisites

You have made the settings in Customizing for **Maintain Conversion Trigger** under **Cross-Application Components** -> **Document Management** -> **Visual Enterprise Generator**.

## Activities

1. You can search documents to be registered by specifying parameters such as document type, document parts, document version and status.
2. Depending on the customizing settings that you make in the customizing activity **Maintain Conversion Trigger**, this report selects documents for registration.
3. The report registers the selected documents for conversion in the table **Registration Entries for Conversion** (**VEG\_REG**).

   > **Note**
   >
   > If a trigger status for conversion maintained for a document type in the customizing is different from the one that you have specified in the report, then the report does not pick any documents for registration.
