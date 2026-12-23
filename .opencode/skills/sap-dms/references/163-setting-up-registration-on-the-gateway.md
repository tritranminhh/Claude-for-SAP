# Setting up Registration on the Gateway
Source: https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/1317b7d3a93c4763a041b49532666fd7/3fe7e4535dd4414de10000000a174cb4.html?locale=en-US&version=2025.001

## Use

Making the settings for **method B** to register the RFC connection on `Gateway`.

**See also**: [Setting up an RFC Destination for a RFC Server](161-setting-up-an-rfc-destination-for-a-rfc-server.md)

## Prerequisites

The following information is required for **method B**:

|  |  |
| --- | --- |
| **Information** | **Description** |
| ProgramID | The ID of your RFC server.  Choose a different ID for each RFC server (such as converter.All2txt.1) |

## Procedure

Replace the text between < and > with the values used in your enterprise.

> **Note**
>
> **Example**
> <GATEWAY\_HOST> Replace with the name of the computer on which your `Gateway` is running.

1. Edit <RFC\_SERVER>.

If you use a template program ( **RunConvUtil.bat** or **RunConvUtil)**, you must include the following information in the file:

set ProgramID=<ProgramID>

set GATEWAY\_HOST=<GATEWAY\_HOST>

set GATEWAY\_SERVICE=<GATEWAY\_SERVICE>

(RunConvUtil.bat) or

ProgramID=<ProgramID>

GATEWAY\_HOST=<GATEWAY\_HOST>

GATEWAY\_SERVICE=<GATEWAY\_SERVICE>

(RunConvUtil)

Otherwise the RFC server must be called with the following parameters:

-a <ProgramID> -g <GATEWAY\_HOST> -x <GATEWAY\_SERVICE>

1. Start <RFC\_SERVER>.

1. Check the messages on the screen ( **RunConvUtil.bat** ) and in the output files ( **RunConvUtil** ).

If, after approximately 30 seconds, you do not receive any error messages, it is likely that everything is in order.

Otherwise check whether you have correctly set <GATEWAY\_HOST> and <GATEWAY\_SERVICE>, and whether the `Gateway` server is operational.

1. Start the transaction SM59 ( **Display and maintain RFC destinations** ) on your system.

- Choose **Create** and enter any name in the **RFC destination** field, for example CONVERTER\_ALL2TXT.
- Enter **T** as the value for **Connection type**.
- Enter a description and confirm your entries.
- Choose **Registration** as the **Activation type**.

- Enter <ProgramID> as the value for **Program ID**.
- Enter <GATEWAY\_HOST> for **Gateway host** and <GATEWAY\_SERVICE> for **Gateway service**. Confirm the entry and save the data.

1. Choose **Test connection**.

- Everything is in order if you see the connection data with the transfer times.

- If, after a while, you see an error message marked in **red**, you need to find the error.

Check whether <RFC\_SERVER> is still running, and if the data <ProgramID>, <GATEWAY\_HOST>, and <GATEWAY\_SERVICE> that you are using in <RFC\_SERVER> is the same as the data that you entered.

Conversion can only occur if the connection test is free of errors.
