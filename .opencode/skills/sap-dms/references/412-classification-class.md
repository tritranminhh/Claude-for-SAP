# Classification Class
Source: https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/1317b7d3a93c4763a041b49532666fd7/1df3fbd721744653aa28eb4bd166430a.html?locale=en-US&version=2025.001

Technical name: `A\_DocumentInfoRecordClass`

Item node that contains Document Info Record (DIR) classification details. Only Read operation is supported. Additionally you can use [Class Data for Classification](https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/1317b7d3a93c4763a041b49532666fd7/b414e320706a4071adec31121ef1f3c1.html?locale=en-US&version=2025.001) to get more details.

## Parameters

| Parameter | Description | Necessity |
| --- | --- | --- |
| DocumentInfoRecordDocType | Document type | Mandatory |
| DocumentInfoRecordDdocNumber | Document number | Mandatory |
| DocumentInfoRecordDocVersion | Document version | Mandatory |
| DocumentInfoRecordDocPart | Document part | Mandatory |
| ClassInternalID | Internal class number | Mandatory |
| KeyDate | Date column | Optional |
| ClassType | Class type | Optional |
| ClassClassfctnAuthGrp | Classification authorization group | Optional |
