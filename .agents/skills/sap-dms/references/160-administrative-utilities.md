# Administrative Utilities
Source: https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/1317b7d3a93c4763a041b49532666fd7/abe8e4535dd4414de10000000a174cb4.html?locale=en-US&version=2025.001

Checking the status of a converter is an important administrative utility. This helps you avoid conversion errors.

Display the status in [Customizing for Conversions](155-maintaining-customizing-for-conversions.md), in activity **Maintain converter**.

Each converter can have one of the following statuses:

| **Status** | **Meaning** |
| --- | --- |
| **Ready for conversions** | No error has occurred yet. |
| **Conversion in execution** | This status can sometimes be incorrect. It may appear after a system crash, for example.  Check whether a conversion is actually running. Set the status: **ready for conversions** when no conversion is actually taking place. |
| **Connection error not ready** | The system sets this status when an error occurs.   - Check the RFC destinations and the installation.  You will find notes about troubleshooting the errors in the field **Error number**. Also read the output files from the communication programs (See: [Installing the Converter](151-installing-the-converter.md)). - Set the status to **Ready for conversions** once everything runs properly.  Rerun a conversion with this converter to ensure that the error was corrected. |
| **No license for the last conversion** | No software license available that is required for the conversion.  The system automatically sets the status: **Ready for conversions** after a short pause.  You can also set this status manually. |
