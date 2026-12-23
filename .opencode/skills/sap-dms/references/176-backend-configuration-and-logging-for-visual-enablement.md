# Backend Configuration and Logging for Visual Enablement
Source: https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/1317b7d3a93c4763a041b49532666fd7/d43bf62d982749e79def4e78461ba0e0.html?locale=en-US&version=2025.001

You can select the conversion engine you want to use for the 3D visualization of
document info record data in the backend Customizing.

The Customizing activity **Define Visual Enablement** allows you to
configure your system for 3D visualization of document info record data. You can select
a visualization strategy to generate and retrieve visualization data, as well as
destinations and the used application. You can generate visualizations with one of these
apps:

- Visual Enterprise Generator (on premise)
- SAP IPD Visualization Model (BTP cloud solution).
**Prerequisites**

- Depending on the selected visualization strategy, the target applications (Visual Enterprise
  Generator, Visualization SaaS application for `SAP Integrated Product
  Development`) need
  to be running. For information on how to set up the SAP Visual Enterprise
  Generator, see [Conversion with SAP Visual Enterprise Generator](353-conversion-with-sap-visual-enterprise-generator.md).
- The SAP Content Server is running. For more information, see **Enabling
  Cross-Domain Requests for URL Retrieval for Visuals** in [Frontend Configuration for Visual Enablement](https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/1317b7d3a93c4763a041b49532666fd7/df938ae2eefb4eaf94579593fc11789d.html?locale=en-US&version=2025.001 "If you want to use the Visualization SaaS application for SAP Integrated Product Developmentfor the 3D visualization of BOM data, you need to carry out the configuration steps described here.").

**Use**

1. Go to transaction `SPRO`, choose **SAP Reference IMG**
   and go to **Logistics – General** → **Product Lifecycle Management** → **Document Management** → **Visual Enablement** → **Define Visual Enablement**.
2. Follow the system documentation to configure the required enablement
   strategy.

   > **Note**
   >
   > If you don't change the default settings here, the system will use the legacy
   > VE Generator settings to retrieve VDS files.

For an overview of the data flow for the integrated processing of SAP 3D Visual
Enterprise Generator, as well as security-related aspects, refer to the [Generator Security Guide](https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/1317b7d3a93c4763a041b49532666fd7/c48bb93491b14a6fa5ea1f4414d0861a.html?locale=en-US&version=2025.001).

**Data Logging**

Logging information helps you evaluate and check the results of visualization-related processes
across systems and per visualization scenario (Visualization SaaS application for `SAP Integrated Product
Development` or Visual
Enterprise Generator).

Use transaction `SLG1`
to open the **Analyze Application Log** and verify logging
information about the creation and retrieval of visualization data.

- For the Visualization SaaS application for `SAP Integrated Product
  Development`, the system
  uses log object `PLM\_PCE\_3DVIZ`, and subobjects `EPD\_CREATE, EPD\_RETRIEVE, and
  EPD\_FILE\_REQUEST`.
- For the Visual Enterprise Generator, you can use transaction `VEG\_JOBMONITOR` to
  check the status of the conversion of CAD originals with the Generator.

> **Note**
>
> You can filter logging results, for example by
> subobject or time interval, to reduce the number of returned data records. The
> default time interval setting is 5 calendar days before the log data is
> archived.
