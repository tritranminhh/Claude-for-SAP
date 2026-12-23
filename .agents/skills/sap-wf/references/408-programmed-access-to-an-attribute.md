# Programmed Access to an Attribute
Source: https://help.sap.com/docs/ABAP_PLATFORM_NEW/a602ff71a47c441bb3000504ec938fea/4f3e5efa42101a50e10000000a42189b.html?locale=en-US&version=202510.001

## Use

Access to the attribute
`Items` of the object type
`VBAK` (sales document). The value of the attribute
`Items` contains a list of object references of the object type
`VBAP` (sales document item).

```
`* Zugriff auf Attribut Items
*************************************************
* Datendeklaration
*************************************************
DATA: VBAK_REF  TYPE SWC_OBJECT.
DATA: VBAP_ITEMS TYPE SWC_OBJECT OCCURS 0.

* Objektreferenz auf Verkaufsbeleg erzeugen
*************************************************
SWC_CREATE_OBJECT VBAK_REF 'VBAK' <Schlüssel VerkBeleg>

* Verkaufsbelegpositionen lesen
*************************************************
SWC_GET_TABLE_PROPERTY VBAK_REF 'Items' VBAP_ITEMS.`
```
