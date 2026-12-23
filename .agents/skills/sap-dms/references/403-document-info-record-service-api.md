# Document Info Record Service API
Source: https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/1317b7d3a93c4763a041b49532666fd7/e5e3aa41c5924883a543c7d751693ab0.html?locale=en-US&version=2025.001

The Document Info Record Service API enables the user to create, update, and delete (mark for deletion) header and description of a
document info record in Document Management (PLM\_DMS). It also enables the user to read Class and Characteristic information of a
document.

Technical Name: `API\_DMS\_PROCESS\_SRV`

Supported object links for a document with the respective operations:

- Product Master: Create, read, or delete
- Change Record: Read
- Bill of Material(BOM): Read

This API is based on OData protocol, and can be consumed in Fiori apps as well as on other user
interfaces.

**Limitation:**

- The service does not cater to any addition or deletion of attachments and
  classification features.
- The service does not hold the profiling of fields from the Define Document type
  Customizing which control the field properties like visibility, optional,
  hidden, and so on.

This service is published on the `SAP Business Accelerator Hub`. For more information about
APIs, see [APIs on SAP Business Accelerator Hub](https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/1317b7d3a93c4763a041b49532666fd7/1e60f14bdc224c2c975c8fa8bcfd7f3f.html?locale=en-US&version=2025.001).

## Service Structure

The service metadata file can be retrieved through
/sap/opu/odata/SAP/API\_DMS\_PROCESS\_SRV/$metadata.

### Service Header

The service header contains information about the service.

You can create, update, and delete the header and description in a document; you can also create and delete object links within a
document. These tasks can be performed on header, description, and object link details by providing appropriate service and URI
options. The response is received in the form of XML stream.

### Entities

The entities contain the service's business data.

| Entity | Description | Link to Details |
| --- | --- | --- |
| Document Info Record ( `A\_DocumentInfoRecord`) | Header information of document | [Document Info Record](404-document-info-record.md) |
| Document Info Record Description (`A\_DocumentInfoRecordDesc`) | Description information of document | [Document Info Record Description](405-document-info-record-description.md) |
| Document Status Value Help ( `A\_DocumentInfoRecordDocStsVH`) | List of status for document type | [Document Status Value Help](406-document-status-value-help.md) |
| Product Object Links (`A\_DocInfoRecdObjLinkProduct`) | Object link product-related information of Document | [Product Object Links](407-product-object-links.md) |
| Bill of Material Object Links (`A\_DocInfoRecdObjLinkBOM`) | BOM Object links related to Document Info Record | [Bill of Material Object Links](409-bill-of-material-object-links.md) |
| Change Record Object Links (`A\_DocInfoRecdObjLinkChgRecd`) | Change Record Object link related to Document Info Record | [Change Record Object Links](408-change-record-object-links.md) |
| Classification Class (`A\_DocumentInfoRecordClass`) | Class information of document | [Classification Class](412-classification-class.md) |
| Classification Class Characteristics (`A\_DocumentInfoRecordClassCharc`) | Class Characteristic information of document | [Classification Class Characteristics](413-classification-class-characteristics.md) |
| Classification Characteristics (`A\_DocumentInfoRecordCharc`) | Characteristic information of document | [Classification Characteristics](410-classification-characteristics.md) |
| Classification Characteristic Values (`A\_DocumentInfoRecordCharcValue`) | Characteristic valuation information of document | [Classification Characteristic Values](411-classification-characteristic-values.md) |

## Service Response

| Parameter | Description |
| --- | --- |
| Request for metadata/Header details/ Description details/Header and description details/status details | On successful read, response will contain the details(header/Item) as per the request URL with a status code ‘200’ and status ‘202’:Accepted in postman |
| Request for Read/Class details/ Class Characteristics details/Characteristics details/ Characteristics valuation details | On successful read, response will contain the details as per the request URL with a status code ‘200’ Accepted in postman |
| Request for creation of document Header/Description/ Header and description/ Status | On successful create, response will contain the details(header/Item) as per the request URL with a status code ‘201’ and status ‘202’:Accepted in postman |
| Request for updating document Header/Description/Status/Header and description | On successful update, response will contain the details(header/Item) as per the request URL with a status code ‘204’ and status ‘202’:Accepted in postman |
| Request for deletion of document Description/ soft delete of Header/ Undo soft Delete of Header | On successful delete, response will contain the details(header/Item) as per the request URL with a status code ‘204’ and status ‘202’:Accepted in postman |
| Request for metadata/Document details/ Object link details/Object key details | On successful read, response will contain the details (object link/Key) as per the request URL with a status code ‘200’. Accepted in Postman |
| Request for creation of document Object link | On successful create, response will contain the details(header/Item) as per the request URL with a status code ‘201’. Accepted in Postman |
| Request for deletion of document Object link | On successful delete, response will contain the details(header/Item) as per the request URL with a status code ‘204’. Accepted in Postman. |

## Authorization Details

You need the following authorization objects:

- `C\_DRAW\_TCD`: required to perform operations on the document info record.
- `C\_DRAW\_BGR`: required only if you have maintained authorization groups for the
  document info record.
- `C\_DRAW\_STA` and `C\_DRAW\_TCS`: required, if
  you have status related information.
- `C\_DRAD\_OBJ`: required to perform operations such as creation and deletion of business object
  links.

## Constraints

- Create, update, and delete multiple documents at the same time.
- Create and delete multiple document objects links simultaneously.

## Activate and Maintain Service

The transaction for activating and maintaining services
is used to maintain all registered services on the SAP Gateway server (hub system) and
to register and activate services. For more information, see [Activate and Maintain Services](https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/1317b7d3a93c4763a041b49532666fd7/bb2bfe50645c741ae10000000a423f68.html?locale=en-US&version=2025.001 "Describes the actions available within the Activate and Maintain Services activity in the IMG.").

## Error Handling

The error log facilitates easy navigation to the affected
source code where you can make the necessary corrections. For more information, see
[Error Log](https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/1317b7d3a93c4763a041b49532666fd7/0ff5ff5082d2793ee10000000a423f68.html?locale=en-US&version=2025.001).

## ETags

The service uses entity tags (ETags) for optimistic concurrency control. That is, if a client requests a modification of a resource on
the back-end server, the ETags of the resource on the client server and on the back-end server are compared to determine whether any
changes were made to the resource on the back-end server. For this service, the If-Match header must be set for all change operations.
The following entity types have ETags assigned to them:

- A\_DocumentInfoRecord
- A\_DocumentInfoRecordDesc
- A\_DocInfoRecdObjLinkProduct
