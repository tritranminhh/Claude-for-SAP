# Default Values for Original Application Files
Source: https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/1317b7d3a93c4763a041b49532666fd7/d9e6e4535dd4414de10000000a174cb4.html?locale=en-US&version=2025.001

## Use

The processing of original application files can be simplified by entering some data, default values, and settings.

## Integration

Settings for some data are put together in a profile that is allocated to a user or an activity group.

## Features

The profiles are defined in Customizing of **Document management** under **General data** → **Define profile**

- You allocate, or assign a profile to a user an activity group.

> **Note**
>
> **Recommendation**
> You allocate, or assign only **one** profile to a user an activity group. When several allocations exist, the system uses the default values of the first reported profile.

- You can enter the following default values and settings in a profile:

- The **workstation application** you want started when displaying or printing an original application file.
- Working directory where the an original application file is to be copied under the following processing situations:

- Automatic storage when a status is set with the indicator **Store originals automatically.**
- Processing of an original application file that is already stored in a secure area.

- **Storage category** for storing the original application file using the Knowledge Provider
