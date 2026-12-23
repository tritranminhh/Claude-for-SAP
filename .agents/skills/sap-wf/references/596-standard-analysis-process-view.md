# Standard Analysis Process View
Source: https://help.sap.com/docs/ABAP_PLATFORM_NEW/a602ff71a47c441bb3000504ec938fea/4f30ef81846c18cae10000000a42189e.html?locale=en-US&version=202510.001

## Use

The standard analysis
**Process View** selects work items according to their position in the process structure. This emphasizes the superordinate workflow and the related multistep task.

This analysis allows you to find out what processes took place, for what reason, and how long they took.

## Integration

The information structure S301 forms the data basis for the standard analysis
**Process View**.

## Prerequisites

The information structure S301 has to be filled with data. This is done by transferring the data to the LIS with the program
**RMCADATA**, that has to be scheduled periodically as a job. The update rules for the standard analysis
**Process View** determine which data from the runtime tables is copied to the information structure S301.

## Features

**Characteristics**

The standard analysis
**Process View** uses the following characteristics: (The characteristics are given in the order in which they are shown).

- **Process definition** (= multistep task whose instances you want to analyze)
- **Process instance** (= workflows as instances of a multistep task)
- **Date**
- **Work Item**

**Key Figures**

For more information, see
[Key Figures Used](594-key-figures-used.md).
