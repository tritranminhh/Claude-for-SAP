# Classification Characteristic Values
Source: https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/1317b7d3a93c4763a041b49532666fd7/5270521be4844cca8fbcfd55d3898058.html?locale=en-US&version=2025.001

Technical name: `A\_DocumentInfoRecordCharcValue`

Item node that contains classification values. Only Read operation is supported.

## Parameters

| Parameter | Description | Necessity |
| --- | --- | --- |
| DocumentInfoRecordDocType | Document type | Mandatory |
| DocumentInfoRecordDocNumber | Document number | Mandatory |
| DocumentInfoRecordDocVersion | Document version | Mandatory |
| DocumentInfoRecordDocPart | Document part | Mandatory |
| ClassType | Class type | Mandatory |
| CharcInternalID | Internal characteristic number without conversion routine | Mandatory |
| CharcValuePositionNumber | Characteristic value counter | Mandatory |
| KeyDate | Date column | Optional |
| CharcValueDependency | Code for value dependency | Optional |
| CharcValue | Characteristic value | Optional |
| CharcFromNumericValue | Lower boundary for numeric value | Optional |
| CharcFromNumericValueUnit | Lower boundary for numeric value unit | Optional |
| CharcToNumericValue | Upper boundary for numeric value | Optional |
| CharcToNumericValueUnit | Upper boundary for numeric value unit | Optional |
| CharcFromDecimalValue | Lower boundary for numeric field | Optional |
| CharcToDecimalValue | Upper boundary for numeric field | Optional |
| CharcFromAmount | Lower boundary for currency field | Optional |
| CharcToAmount | Upper boundary for currency field | Optional |
| Currency | Currency key | Optional |
| CharcFromDate | Lower boundary for Date-Interval | Optional |
| CharcToDate | Upper boundary for Date-Interval | Optional |
| CharcFromTIme | Lower boundary for Time-Interval | Optional |
| CharcToTime | Upper boundary for Time-Interval | Optional |
| CharacteristicAuthor | Classification: Author | Optional |
| CharcMaintAuthGrp | Authorization group for characteristics maintenance | Optional |
