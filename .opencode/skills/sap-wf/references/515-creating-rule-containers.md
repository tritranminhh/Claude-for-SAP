# Creating Rule Containers
Source: https://help.sap.com/docs/ABAP_PLATFORM_NEW/a602ff71a47c441bb3000504ec938fea/4eef5185482157dce10000000a421bc1.html?locale=en-US&version=202510.001

## Use

The rule container for an agent determination rule based on evaluation paths must contain only the
**Organizational Management Object** for which the evaluation path is to be applied. At runtime the system fills the rule container from the workflow or task container using binding.

## Prerequisites

You are on the
**Rule: Change** or
**Rule: Create** screen, on the
tab page.

## Procedure

Create the following container elements by performing the steps listed below:

|  |  |  |
| --- | --- | --- |
| **Name** | **Data type reference** | **Description** |
| `OType` | `OBJEC-OTYPE` | Type of the **Organizational Management object** |
| `ObjID` | `OBJEC-REALO` | ID of the **Organizational Management object** |
| `Org_Agent` | `WFSYST-AGENT` | **Organizational Management object** |

1. Choose
.

The
**Change Container Element** dialog box appears.

1. Make entries in the Element, Name, and Short Description fields.
2. Create the required ABAP dictionary reference for the container element.
3. Repeat steps 1 to 3 until you have defined all the elements for the rule container.

## Result

The rule container contains elements with which an Organizational Management object can be transferred. At runtime either the container elements
`OType` and
`ObjID` or the container element
`Org_Agent` must be filled. If all container elements are filled, only the value transferred in
`Org_Agent` is evaluated.
