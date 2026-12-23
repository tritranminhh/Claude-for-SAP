# Selection of Conversion Engine
Source: https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/1317b7d3a93c4763a041b49532666fd7/4a1b9668ec6c454198fb787b3413cc78.html?locale=en-US&version=2025.001

Conversion engines are used to create 3D models either from VDS files in the Visual
Enterprise Generator or from BTP.

As part of **Visual Enablement** to generate visuals, there is a new
version of the Visual Enterprise Generator for improved performance (faster
generation of VDS files, for example). Additionally, as an alternative to using VDS
files, you can select PLM Visualization as conversion engine to create 3D models
from BTP.

To activate the available visualization strategies, you can select one of the following
conversion engines:

- **VE Generator (Legacy)**: The Visual Enterprise Generator
  as it has been in use today, using VDS files.
- **VE Generator**: The optimized version of the Visual
  Enterprise Generator, using VDS files.
- **SAP PLM Visualization**: Instead of using the Visual
  Enterprise Generator, this function starts an API call to the BTP
  visualization solution to create a 3D model on BTP.

To view the files, you can continue using the standard SAP GUI in SAP 3D Visual Enterprise
Viewer or in the SAP Business Client). You can also continue using the legacy Visual
Enterprise Generator, but we recommend using the new version **with VE
Generator**, or **with SAP PLM Visualization** in
the customizing menu for **Visual Enablement**. Customization of
**Visual Enablement** is independent of the overall
function.

> **Note**
>
> This capability does not affect the conversion workflow as shown in [Conversion with SAP Visual Enterprise Generator](353-conversion-with-sap-visual-enterprise-generator.md), which you need to implement
> anyway.

## Activities

In the Customizing for **Visual Enablement** under **Cross-Application Components** → **Document Management**, you can configure your system for 3D visualization and select a
visualization strategy for the generation and retrieval of visualization data.

Follow the instructions described in [Backend Configuration and Logging for Visual Enablement](176-backend-configuration-and-logging-for-visual-enablement.md "You can select the conversion engine you want to use for the 3D visualization of document info record data in the backend Customizing.").
