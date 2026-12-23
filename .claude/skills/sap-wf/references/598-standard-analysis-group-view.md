# Standard Analysis Group View
Source: https://help.sap.com/docs/ABAP_PLATFORM_NEW/a602ff71a47c441bb3000504ec938fea/4f30ee07846c18cae10000000a42189e.html?locale=en-US&version=202510.001

## Use

You can use the standard analysis
**Group View** to answer queries on a particular object type. This object is not a central object that is processed directly in the work item, but an object that has an ordering role in the process environment.

> **Note**
>
> **Example**
> An analysis must be made in connection with the processing of production orders. This analysis originates in the higher-level sales order.

## Integration

The information structure S303 forms the data basis for the standard analysis
**Group View**.

The
**Group View** is based on the object that is referenced in the task container element
**\_WI\_Group\_ID**. This container element is not filled as standard. For purposes of grouping and analysis it must be given an object reference explicitly by using binding.

> **Note**
>
> **Example**
> For the example above, this means that:
> In the element
> **\_WI\_Object\_ID** of the task container, each of the work items for processing a production order references one object of the type
> **Production Order**.
> In addition to this, in each task container, the element
> **\_WI\_Group\_ID** has to be filled with the object reference to the sales order relating to the
> **production order**.

## Prerequisites

The information structure S303 has to be filled with data. This is done by transferring the data to the LIS with the program
**RMCADATA**, that has to be scheduled periodically as a job. The update rules for the standard analysis
**Group View** determine which data from the runtime tables is copied to the information structure S303.

## Features

**Characteristics**

The standard analysis
**group view** uses the following characteristics: (The characteristics are given in the order in which they are shown).

- **Group type** (object type of the object referenced in \_WI\_Group\_ID)
- **Group** (concatenated key fields of the referenced object)
- **Task**
- **Date**
- **Work Item**

**Key Figures**

For more information, see
[Key Figures Used](594-key-figures-used.md).
