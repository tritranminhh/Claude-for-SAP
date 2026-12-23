# Screen Container and Customer-Specific Subscreen
Source: https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/1317b7d3a93c4763a041b49532666fd7/b4e5e4535dd4414de10000000a174cb4.html?locale=en-US&version=2025.001

## Communication of Screens

The flow logic of the screen container from the SAP system (subscreen 1500) includes an interface for calling customer-specific processing screens for object link.

The customer-specific processing screen (screen type **Subscreen** ) includes a table control for the preparation and processing of link data. The functions that are used to process the object link data are part of the program for screen container 1500.

The following graphic shows in simplified form the communication between screen container 1500 and the customer-specific subscreen.

![diagram](images/239-screen-container-and-customer-specific-subscreen-img1.png)

## Screens Dependent On Transaction

Depending on the current processing situation (transaction), the customer-specific subscreen is, using the screen container, generated for the maintenance of link data. If you program the subscreen to process link data, you need to note the flow logic for the corresponding screen container.

| Transaction | Screen Container |
| --- | --- |
| CV01N Creates document  CV02N Changes document  CV03N Displays document | [Maintain Link Data](240-subscreens-for-processing-of-link-data.md) Function group CV130, subscreen 1500 |
| CV04N Finds document | [Search for Document Using Link Data](241-subscreens-for-document-search-using-link-data.md) Function Group CV100, subscreen 1500 |

## Customizing

To enable the system to generate a customer-specific subscreen, you need to choose **Document Management** in the settings in Customizing.

See: [Enhancement Without Modification of the Object Links](238-enhancement-without-modification-of-the-object-links.md).
