# Document Info Record
Source: https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/1317b7d3a93c4763a041b49532666fd7/c3150b547e724dcb9231634b6f233aa5.html?locale=en-US&version=2025.001

Technical name: `A\_DocumentInfoRecord`

Header node that contains the Document InfoRecord type header fields.

## Parameters

| Parameter | Description | Necessity |
| --- | --- | --- |
| DocumentInfoRecordDocType | Document Type | Mandatory |
| DocumentInfoRecordDocVersion | Document Version | Mandatory |
| DocumentInfoRecordDocPart | Document Part | Mandatory |
| DocumentInfoRecordDocNumber | Document Version | Optional |
| InternalDocumentStatus | Document Status | Optional |
| LaboratoryOrDesignOffice | Laboratory | Optional |
| AuthorizationGroup | Authorization group | Optional |
| ChangeNumber | Change Number | Optional |
| DocInfoRecdIsMarkedForDeletion | Document is Marked for deletion or not. It is used for soft delete. If the Header is deleted then the document will be marked for deletion and can be reverted. | Optional |
| IsDocInfoRecdCreatedFromCAD | If document is created form CAD then this field is true. | Optional |
| IsDocInfoRecdStructure | If document Header is structure | Optional |
| ResponsiblePersonName | Name of the Person who created the document | Optional |
| CreationDateTime | Date and time of the document got created | Optional |
| CreatedByUser | Name of the person who created the document | Optional |
| ChangedDateTime | Last date and time when the document was changed or updated | Optional |
| LastChangedByUser | Name of the person who last edited/changed/updated the document | Optional |
