# Default Settings
Source: https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/1317b7d3a93c4763a041b49532666fd7/18babd52494c494ee10000000a423f68.html?locale=en-US&version=2025.001

## Use

You can define user-specific default values for the key fields of the document info record. These default values can help you when you enter data. These values are defined as set/get parameters.

The following overview shows which values the system chooses in the different processing situations.

| Processing situation | Values that are determined |
| --- | --- |
| **Start of document maintenance** (after you start the system) | Default value from the presettings (available for document management (DM) on SAP GUI and PLM Web UI) |
| **Further maintenance** | Value last entered (only available for DM on SAP GUI) |

## More Information

[Default Settings (SAP GUI)](40-default-settings-sap-gui.md)

[Default Settings (PLM Web UI)](41-default-settings-plm-web-ui.md)
