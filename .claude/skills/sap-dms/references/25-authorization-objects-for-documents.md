# Authorization Objects for Documents
Source: https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/1317b7d3a93c4763a041b49532666fd7/409ce452eb13ec2de10000000a423f68.html?locale=en-US&version=2025.001

## Definition

The document management authorization objects are elements of the standard system authorization concept.

They enable you to use complex authorizations for processing documents and their original application files.

## Use

Document processing is organized in accordance with your company’s structure. Master data for all application areas is often created at one central location. Data that is specific to an application area is then added using the **Change** function.

The authorization system can be set up accordingly. Access authorizations are controlled via various authorization objects.

If you want to link the document to other SAP objects, the system also executes the authorization checks from the appropriate application areas while you are processing.

> **Note**
>
> **Example**
> If you execute document management functions from within engineering change management, the system checks the authorizations for engineering change management. The authorization objects are allocated to the **Production Planning** object class.



> **Note**
>
> You need not know the individual authorization objects in detail if you generate the
> authorization profiles for the individual activity
> groups.

## Structure

The authorization objects for documents are assigned to the **Document Management** object class. The following authorization objects are defined for document management in the standard system.

**Authorization Object C\_DRAW\_TCD (Activities for Documents)**

The following table shows authorization object `C\_DRAW\_TCD`. This object controls which users can process which document info records, based on a combination of activity and document type.

| Fields | Possible Values | Description |
| --- | --- | --- |
| `ACTVT`  (Activity) | 01  02  03  06  17 | Create  Change  Display  Delete  Maintain number range object |
| `DOKAR`  (Document type) |  | The activities can be executed for the document type. |

**Authorization Object C\_DRAW\_TCS (Status Dependent Authorization)**

The following table shows authorization object `C\_DRAW\_TCS`. This object controls which users can process which document info records, based on a combination of activity, document type, and status.

| Fields | Possible Values | Description |
| --- | --- | --- |
| `ACTVT`  (Activity) | 01  02  03  06 | Create  Change  Display  Delete |
| `DOKAR`  (Document type) |  | The activities can be executed for the document type. |
| `STATUS`  (Document status) |  |  |

**Authorization Object C\_DRAW\_STA (Document Status)**

The following table shows authorization object `C\_DRAW\_STA`. This object controls which status(es) can be set for which document type.

| Fields | Description |
| --- | --- |
| `DOKAR`  (Document type) | The statuses are allowed for this document type. |
| `DOKST`  (Document status) |  |

**Authorization Object C\_DRAW\_BGR (Authorization Group)**

The following table shows authorization object `C\_DRAW\_BGR`. This authorization object allows you to limit access to individual documents.

| Fields | Possible Values | Description |
| --- | --- | --- |
| `BEGRU`  (Authorization group) | 0000 – ZZZZ | Used to restrict the authorizations for document maintenance further. |

**Authorization Object C\_DRAW\_DOK (Document Access)**

The following table shows authorization object `C\_DRAW\_DOK`. This authorization object controls which original data of a specific document type there are access authorizations for.

| Fields | Possible Values | Description |
| --- | --- | --- |
| `ACTVT`  (Activity) | 52  53  54  55  56  57 | Change application start  Display application start  Display archive application  Change archive application  Display archive  Store archive |
| `DOKAR`  (Document type) |  | Here you enter the document type that access to original data is allowed for. |

**Authorization Object C\_DRAD\_OBJ (Object Link)**

The following table shows authorization object `C\_DRAD\_OBJ`. This object controls which users can process which document info records, based on a combination of activity, object, and status.

| Fields | Possible Values | Description |
| --- | --- | --- |
| `ACTVT`  (Activity) | 01  02  03  06 | Create  Change  Display  Delete |
| `DOKOB`  (Object) |  | You must enter the data base table for the objects here (for example, MARA for material record). |
| `STATUS`  (Document status) |  |  |

**Authorization Object PLM\_DIR**

The following table shows authorization object `PLM\_DIR`. This object is relevant if you use access control management on the PLM Web UI.

| Fields | Possible Values | Description |
| --- | --- | --- |
| `ACTVT`  (Activity) | 01 | Create or generate |
| 02 | Change |
| 03 | Display |
| 06 | Delete |
| 22 | Enter, include, assign |
| 53 | Display application start |
| 70 | Administer |
| 71 | Analyze |
| 80 | Print |
| A3 | Change status |
| PU | Publish |
| V1 | Create version |

**Authorization Object PLM\_DIR2**

The following table shows authorization object `PLM\_DIR2`, which is relevant for the document browser on Web UI.

| Fields | Possible Values | Description |
| --- | --- | --- |
| `ACTVT`  (Activity) | 36 | Extended maintenance  For example, this controls whether document structures can be created using CAD integration. A user with this authorization can edit document structures for which the **CAD Indicator** checkbox is selected in the document browser and also delete documents in the document browser. |
| 43 | Release  For example, this allows users to release a document object that is ready for handover to manufacturing. |

> **Note**
>
> For document management on SAP GUI, there are additional checks for document distribution (see [Authorization Objects for Document Distribution](322-authorization-objects-for-document-distribution.md)).

## More Information

[Access Control Management](26-access-control-management.md)

[Authorizations](18-authorizations.md)
