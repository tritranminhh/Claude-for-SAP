# Extending the Mapping Class
Source: https://help.sap.com/docs/ABAP_PLATFORM_NEW/a602ff71a47c441bb3000504ec938fea/0c92104f2be64159b8ae96436c88a339.html?locale=en-US&version=202510.001

If technical keys are used, further methods of the mapping class have to be
redefined.

## Prerequisites

The corresponding mapping class has been created.

## Procedure

In the mapping class, redefine at least the following methods:
`CONVERT_KEY`, `DOWNGRADE_KEY`,
`DOWNGRADE_LOGICAL_KEY`, `GET_LOGICAL_KEY`,
`GET_OBJECT_KEY`,
`GET_LOGICAL_KEY_STRUCTURE`.

| Method Name | Description |
| --- | --- |
| CONVERT\_KEY | The method converts a key of any version into a key that adheres to the current version.  For more information, look here [Implementing a Mapping Class](421-implementing-a-mapping-class.md "To adapt business object (BO) types to the new key handling schema, you have to implement a corresponding mapping class. The mapping class has to implement the IF_SWO_KEY_CONVERTER interface.") |
| DOWNGRADE\_KEY | The method converts a key that adheres to the current version into an older version.  For more information, look here [Implementing a Mapping Class](421-implementing-a-mapping-class.md "To adapt business object (BO) types to the new key handling schema, you have to implement a corresponding mapping class. The mapping class has to implement the IF_SWO_KEY_CONVERTER interface.") |
| GET\_LOGICAL\_KEY\_STRUCTURE | The method returns the name of the structure that is used for the logical key. |
| GET\_LOGICAL\_KEY | The method converts an object key into a logical key. |
| GET\_OBJECT\_KEY | The method converts a logical key into an object key that adheres to the current key version. |
| DOWNGRADE\_LOGICAL\_KEY | The method converts a logical key into a lower version. |

> **Note**
>
> For more information, see the comments in the `IF_SWO_KEY_CONVERTER`
> interface.

## Results

The key converter is now able to handle logical keys.
