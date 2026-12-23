# Generate PDF from SAP 3D Visual Enterprise (Right Hemisphere) File
Source: https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/1317b7d3a93c4763a041b49532666fd7/ba2639b76c07428c8dafa2bf4ba1de84.html?locale=en-US&version=2025.001

## Use

You use this report to generate a PDF file from an RH file. The generated PDF file contains business data associated with the document information record or material you provide as input. The report identifies the tagging information for the document from the related RH file and the business data from SAP `S/4HANA`. This information is sent to SAP 3D Visual Enterprise Generator which creates the PDF and sends it to Document Management (DM). The PDF is attached to the document as an original.

> **Note**
>
> To generate a PDF file from the RH file enter `BOM BASIC VIEWS PDF TEMPLATE CONVERSION` in the **Configuration ID** field.

## Prerequisites

You have made the Customizing settings in **Maintain Conversion Trigger** under **Cross-Application Components** → **Document Management** → **Visual Enterprise Generator**.
