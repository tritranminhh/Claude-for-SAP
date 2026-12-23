# Selecting Original Application Files for Distribution
Source: https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/1317b7d3a93c4763a041b49532666fd7/a1e5e4535dd4414de10000000a174cb4.html?locale=en-US&version=2025.001

## Use

You must select the original application files for distribution. The selection is based on the entry made for the workstation application that was used to process the original application files.

## Procedure

You can determine which original application files you want to distribute in the following ways:

- **Maintenance of the Recipient List**

You can enter a workstation application for each document to be distributed. All original application files that were processed with the entered workstation application are distributed.

If only **one** workstation application is defined for the document that is to be distributed when distribution for the reported recipient list starts this workstation application is set as default.

- **Definition of the Document Type**

Setting which original application files you want to distribute is done dependent on the workstation application. Enter a default value for the workstation application when defining the document type. At the start of distribution the system sets the original application files that were processed with the workstation application as default to be distributed.

If only **one** workstation application was chosen in a document then this one is set to default.

- **Using the SAP Enhancement CVDI0010**

You can set in an enterprise-specific program from which workstation application you want to distribute the original application files.
