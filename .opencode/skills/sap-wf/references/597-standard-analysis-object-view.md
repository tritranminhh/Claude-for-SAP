# Standard Analysis Object View
Source: https://help.sap.com/docs/ABAP_PLATFORM_NEW/a602ff71a47c441bb3000504ec938fea/4f30ee82846c18cae10000000a42189e.html?locale=en-US&version=202510.001

## Use

You can use the standard analysis
**Object View** to answer queries on a particular object type.

> **Note**
>
> **Example**
> What has been done in the area of notifications of absence and how long did it take?

## Integration

The information structure S302 forms the data basis for the standard analysis
**Object View**.

The
**Object View** is based on the object that is referenced in the mandatory task container element
**\_WI\_Object\_ID**. This container element is always filled for dialog work items.

## Prerequisites

The information structure S302 has to be filled with data. This is done by transferring the data to the LIS with the program
**RMCADATA**, that has to be scheduled periodically as a job. The update rules for the standard analysis
**Object View** determine which data from the runtime tables is copied to the information structure S302.

## Features

**‎Characteristics**

The standard analysis
**Object View** uses the following characteristics: (The characteristics are given in the order in which they are shown).

- **Object type** (of the object referenced in \_WI\_Group\_ID)
- **Object** (= concatenated key fields of the referenced object)
- **Task ID**
- **Date**
- **Work Item**

**Key Figures**

For more information, see
[Key Figures Used](594-key-figures-used.md).
