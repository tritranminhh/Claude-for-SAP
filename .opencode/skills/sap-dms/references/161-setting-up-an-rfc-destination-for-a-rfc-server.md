# Setting up an RFC Destination for a RFC Server
Source: https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/1317b7d3a93c4763a041b49532666fd7/e2e5e4535dd4414de10000000a174cb4.html?locale=en-US&version=2025.001

## Use

There are two methods for setting up RFC destinations:

- [Method A:](162-setting-up-the-program-start-using-gateway.md) Set up for starting the program using the `Gateway`
- [Method B](163-setting-up-registration-on-the-gateway.md)Registration on the `Gateway`

Below are the methods with a comparison of their advantages and disadvantages:

|  | **Method A** | **Method B:** |
| --- | --- | --- |
| Advantages | - The program only runs when it is actually needed. - The system is more stable.  You can usually continue working even if the conversion server is restarted. | - Works on all operating systems. - Simple installation. |
| Disadvantages | - Only works when the conversion server is running on UNIX. - Installation is very complex. | Program always runs in the background.  If the program is halted, for example, because the conversion server has been restarted, it must be restarted. |
| Use | This method is highly recommended if you have a conversion server running UNIX. | This method is best for conversion servers using Microsoft Windows NT. |

## Information for Setting up an RFC Destination

The following information is required for **both** methods:

| **Information** | **Meaning** |
| --- | --- |
| GATEWAY\_HOST | Name of the computer where the `Gateway` is running (for example hs0009) |
| GATEWAY\_SERVICE | `Gateway` Service you are using (such as sapgw01) |
| RFC\_SERVER | Complete path name of the program on the conversion server where you want to set up the RFC destination (for example /usr/converter/All2txt/StartConvUtil) |
