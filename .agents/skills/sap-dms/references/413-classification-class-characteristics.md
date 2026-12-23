# Classification Class Characteristics
Source: https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/1317b7d3a93c4763a041b49532666fd7/7876ed89d2c3418d851d7dbee7328946.html?locale=en-US&version=2025.001

Technical name: `A\_DocumentInfoRecordClassCharc`

Item node that contains Document Info Record (DIR) characteristic details of the class.
Only Read operation is supported.

## Parameters

| Parameter | Description | Necessity |
| --- | --- | --- |
| DocumentInfoRecordDocType | Document type | Mandatory |
| DocumentInfoRecordDocNumber | Document number | Mandatory |
| DocumentInfoRecordDocVersion | Document version | Mandatory |
| DocumentInfoRecordDocPart | Document part | Mandatory |
| ClassInternalID | Internal class number | Mandatory |
| CharcInternalID | Internal characteristic number without conversion routine | Mandatory |
| KeyDate | Date column | Optional |
| ClassType | Class type | Optional |
| CharcMaintAuthGrp | Authorization group for characteristics maintenance | Optional |
