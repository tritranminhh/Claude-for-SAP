# Confirming Output
Source: https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/1317b7d3a93c4763a041b49532666fd7/03e6e4535dd4414de10000000a174cb4.html?locale=en-US&version=2025.001

## Use

When you start the distribution, you can define whether a check for the output of the originals is supported. This check is useful, for example, if the original application files are to be printed on a printer using distribution type PRT. In this case, you must check whether the printer really has printed the data, and then you must confirm this in the distribution log.

> **Note**
>
> At the same time, the person who initiated the distribution, or the distribution point, receives a work item in their inbox. This work item shows that the person responsible has to check the output of the package. All the part orders in the package are displayed when this task is performed in the SAPoffice inbox. You must execute the
> **Confirm output**
> function.

## Prerequisites

1. The system checks whether the distribution type supports an output check. You make the settings for this in Customizing for the
   **Document Management System**
   under
   **Document distribution** → **Distribution type** → **Define distribution type** → **.**
2. **Check output**
   indicator
3. You must set the
   **Check output**
   indicator for manual distribution.

   If the distribution is started automatically by an event with a chosen context, this context must support the output check. You make the settings for this in Customizing for the
   **Document Management System**
   under
   **Document distribution** → **Context** → **Define context** → **.**
4. Part orders that an output check is to be made for are indicated in the distribution log by the status WO (
   **Check output**
   ).

## Procedure

1. Select the part order that you want to confirm the output check for.
2. Choose
   **Extras** → **Confirm output** → **.**

## Result

The system changes the part order status. If a confirmation of receipt is supported, the status is set to WR (
**Confirm receipt**
); otherwise it is set to OK (
**Distribution completed successfully**
).
