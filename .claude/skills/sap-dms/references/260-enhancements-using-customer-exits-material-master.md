# Enhancements Using Customer Exits (Material Master)
Source: https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/1317b7d3a93c4763a041b49532666fd7/9414c453f57eb44ce10000000a174cb4.html?locale=en-US&version=2025.001

## Use

To optimize the workflows, you can change certain functions of the standard material
master by using
customer exits.

> **Note**
>
> **Example**
> You can tailor the display of the material number to your requirements by using
> the SAP enhancement MGA00003. If, for example, a material has the number 123,
> you can use this enhancement to determine that the material number is to be
> displayed with a prefix such as MAT-. (The number 123 is still saved in the
> database.)

You can find further information in the component **Changing the SAP
Standard (BC)**, under [Customer Exits](https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/1317b7d3a93c4763a041b49532666fd7/c81975cc43b111d1896f0000e8322d00.html?locale=en-US&version=2025.001).

## Features

The following overview displays which enhancements are available for the material
master via the customer exits.

**Enhancements for Function Group XMG0 (General)**

|  |  |  |
| --- | --- | --- |
| **Use** | **Enhancement** | **Function Module** |
| Enhancement and addition of checks and (limited) changes to data | MGA00001 | EXIT\_SAPLMGMU\_001  (Enhancements for material master tables) |
| Control for the material number assignment | MGA00002 | EXIT\_SAPLMG02\_001  (Internal number assignment) Contain Include ZXMG0U03  EXIT\_SAPLMG02\_002  (External number assignment) Contain Include ZXMG0U04 |
| Control for the material number display | -{}- MGA00003 | EXIT\_SAPLOMCV\_001  (Number conversion from display format to database format (input: start))  EXIT\_SAPLOMCV\_002  (Number conversion from display format to database format (input: end))  EXIT\_SAPLOMCV\_901  (Number conversion from display format to database format (input: start))  EXIT\_SAPLOMCV\_902  (Number conversion from display format to database format (input: end)) |

**Enhancements for Function Group XMGV (Distribution of Material Master Data
via ALE)**

|  |  |  |
| --- | --- | --- |
| **Use** | **Enhancement** | **Function Module** |
| Distribution via ALE | MGV00001 | EXIT\_SAPLMV01\_002  (IDoc generation)  EXIT\_SAPLMV02\_002  (IDoc posting) |

**Enhancements for Function Group XMG3 (Filter Objects for Material Master
Distribution)**

|  |  |  |
| --- | --- | --- |
| **Use** | **Enhancement** | **Function Module** |
| Read customer-specific filter objects for a material | MGV00002 | EXIT\_SAPLMV03\_001 |

**Enhancements for Function Group <> for Articles**

|  |  |  |
| --- | --- | --- |
| **Use** | **Enhancement** | **Function Module** |
| <> | MGW00002 | EXIT\_SAPLMG72\_001  Internal Number  Contain Include ZXMG1U02 |
|  | MGW00002 | EXIT\_SAPLMG72\_002  External Number  Contain Include ZXMG1U03 |
|  | MGW00002 | EXIT\_SAPLMGNK\_003  Assignment of No. of Variants  Contain Include ZXMG1U04 |

## Checking User Enhancement Objects (MGW00002 or MGA00002)

1. Execute transaction **SMOD**
2. Specify the user enhancement object -(MGW00002 or MGA00002)
3. On searching you can view
   - Attributes
   - Components
   - Documentation
4. Explore the function module in function exits like importing parameter,
   Exporting Parameter, name of **ZX** Include.
5. Create a report with the same **ZX** include
   name.
6. Write your logic for pattern or nomenclature for the number assignment in
   the report.
7. Activate the report.

## Activating User Enhancement Objects

1. Execute transaction **CMOD**
2. Create a new Project with description.
3. Assign the Enhancement Objects
4. Activate the Enhancements Objects.

**See also:**

[Material Number](https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/1317b7d3a93c4763a041b49532666fd7/977cbd534f22b44ce10000000a174cb4.html?locale=en-US&version=2025.001)

[Transfer and Distribution of Material Master Data](https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/1317b7d3a93c4763a041b49532666fd7/6214c453f57eb44ce10000000a174cb4.html?locale=en-US&version=2025.001)
