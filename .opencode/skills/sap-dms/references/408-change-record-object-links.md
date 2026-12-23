# Change Record Object Links
Source: https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/1317b7d3a93c4763a041b49532666fd7/74b0f6ed3cd14866adec7de1f61e846c.html?locale=en-US&version=2025.001

Technical name: `A\_DocInfoRecdObjLinkChgRecd`

Item node that contains the Document Info Record (DIR) change record object link details.
Only read operation is handled and filter is set based on change record object type.

## Parameters

| Parameter | Description | Necessity |
| --- | --- | --- |
| DocumentInfoRecordDocType | Document Info Record Document Type | Mandatory |
| DocumentInfoRecordDocVersion | Document Info Record Version | Mandatory |
| DocumentInfoRecordDocPart | Document Info Record Part | Mandatory |
| DocumentInfoRecordDocNumber | Document Info Record Number | Mandatory |
| LinkedSAPObject | Linked SAP Object | Mandatory |
| LinkedSAPObjectKey | Linked SAP Object Key | Mandatory |
| DocObjectLinkCounter | Document Object Link Counter | Mandatory |
