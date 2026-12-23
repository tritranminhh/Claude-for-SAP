# Standard Analysis Organization View
Source: https://help.sap.com/docs/ABAP_PLATFORM_NEW/a602ff71a47c441bb3000504ec938fea/4f30ef00846c18cae10000000a42189e.html?locale=en-US&version=202510.001

## Use

The standard analysis
**Organization View** selects work items according to their position in the organizational plan.

This emphasizes the agents and their department. This analysis allows you to find out who did what, and how long did they take.

## Integration

The information structure S300 forms the data basis for the standard analysis
**Organization View**.

## Prerequisites

The information structure S300 has to be filled with data. This is done by transferring the data to the LIS with the program
**RMCADATA**, that has to be scheduled periodically as a job. The update rules for the standard analysis
**Organization View** determine which data from the runtime tables is copied to the information structure S300.

## Features

**Characteristics**

The standard analysis
**Organization View** uses the following characteristics: (The characteristics are given in the order in which they are shown).

- **Organizational unit** to which the agent belongs (through the agent's position)
- **Agent**
- **Task ID**
- **Date** of final processing
- **Work Item**

**Key Figures**

For more information, see
[Key Figures Used](594-key-figures-used.md).
