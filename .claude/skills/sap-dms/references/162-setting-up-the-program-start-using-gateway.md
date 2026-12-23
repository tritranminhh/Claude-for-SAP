# Setting Up the Program Start Using Gateway
Source: https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/1317b7d3a93c4763a041b49532666fd7/86e6e4535dd4414de10000000a174cb4.html?locale=en-US&version=2025.001

## Use

Making the settings for using **method A** to make `Gateway` start a program that opens the RFC connection.

**See also**: [Setting Up an RFC Destination for a RFC Server](161-setting-up-an-rfc-destination-for-a-rfc-server.md)

## Prerequisites

The following information is required for **method A**:

|  |  |
| --- | --- |
| **Information** | **Description** |
| GATEWAY\_USER | Name of the user who started `Gateway` on GATEWAY\_HOST |
| CONVERTER\_HOST | Name of conversion server (such as hs100) |

## Procedure

In the following procedure, you replace the expression between < and > with the values used in your enterprise.

> **Note**
>
> **Example**
> <GATEWAY\_HOST> Replace with the name of the computer where your `Gateway` is running.

1. Create a user with the name <GATEWAY\_USER> on the conversion server.

1. Log on to the conversion server with the user <GATEWAY\_USER>.

1. Create or modify the file **$HOME/.rhosts**.

1. Add the line <GATEWAY\_HOST> to the file **$HOME/.rhosts**.

1. Set the access authorization for the file using the following values: **-rw-r--r--**

   (for example, with chmod 644 $HOME/.rhosts).

If problems occur, read the **main page** for the command **remote login**. Use the command **man remsh** or **man rsh**, depending on the computer. Or contact a UNIX specialist.

In some cases the `Gateway` computer must entered twice (in two lines) in the file **$HOME/.rhosts**; once with and once without the domain name.

> **Note**
>
> **Example**
> hs0009
> hs0009.sap-ag.de

1. Set the access authorization for <RFC\_SERVER> so that <GATEWAY\_USER> is authorized for at least **r-** and **x-**.

> **Note**
>
> **Example**
> chmod 755 <RFC\_SERVER>

1. Give the user <GATEWAY\_USER> authorization to write to the files and directories on which the <RFC\_SERVER> writes.

If you are using the SAP template program, you must give authorization to the <GATEWAY\_USER> to write to the directories where <RFC\_SERVER> is located.

1. Start the transaction SM59 ( **Display and maintain RFC destinations** ) on your system

- Choose **Create** and enter any name in the **RFC destination** field, for example CONVERTER\_ALL2TXT.
- Enter **T** as the value for **Connection type**.
- Enter a description and confirm your entries.

1. Choose the value **Start on Explicit Host** as **Activation type**.

- Enter the value <RFC\_SERVER> for **Program** and <CONVERTER\_HOST> for **Target machine**.
- Enter <GATEWAY\_HOST> for **Gateway host** and <GATEWAY\_SERVICE> for **Gateway service**. Confirm the entry and save the data.

1. Choose **Test connection**.

- Everything is in order if you see the connection data with the transfer times.
- If, after a while, you see an error message marked in **red**, you need to find the error.

> **Note**
>
> There are the two following causes for errors:

- Error A:

  The program <RFC\_SERVER> could not be started.
- Error B:

  No link for the started program.

To determine the cause of the error, insert in program <RFC\_SERVER> the command to create files, such as touch $HOME/ConvUtilstartet. If the program could be started, the problem is caused by error B. In this case, check the RFC destination (transaction sm59, entries <GATEWAY\_HOST> and <GATEWAY\_SERVICES>).

No files exist when:

- The user <GATEWAY\_USER> does not have authorization to write to the files.
- Start using **remsh** or **rsh** was unsuccessful (error A).

> **Note**
>
> **Recommendation**
> Check the procedure. You can find information in the UNIX help ( **man remsh** or **man rsh** ).
> Conversion can only occur if the connection test is free of errors.
