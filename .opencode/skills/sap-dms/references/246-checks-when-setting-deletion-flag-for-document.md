# Checks when Setting Deletion Flag for Document
Source: https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/1317b7d3a93c4763a041b49532666fd7/77e8e4535dd4414de10000000a174cb4.html?locale=en-US&version=2025.001

If you set the deletion indicator for a document, BAdI method DELETE\_CHECK (checks when setting deletion flag for document) is called.

In the SAP system, the deletion indicator ensures that a document is deleted in the following processing situations:

- using the report **MCDOKDEL**
- after the archiving session

If you do not want to delete an existing object-document link for your object, you can initiate an exception message with this method. Create a message using the following template:

message e000(26) with 'TEXT' raising no\_delete.
