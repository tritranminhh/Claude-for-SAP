# Classifying Object Links
Source: https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/1317b7d3a93c4763a041b49532666fd7/22e7e4535dd4414de10000000a174cb4.html?locale=en-US&version=2025.001

## Use

Sometimes additional link information is useful when you link a document with an SAP object. Classification makes it possible for you to characterize a document - SAP object link (for example, Customer DEBI-US51) by using characteristics.

For example, you can add additional project information, such as persons responsible or organizational data, to a document - material link.

## Integration

You can maintain classification in either the document info record or in the master record for the object (for example, customer DEBI-US51). You maintain the essential classification data in the classification system.

## Prerequisites

You can only classify an object link when you have activated the additional functions in Customizing **Document management**. You make the required settings under **Define document types** → **Define object links.**

You must have linked the document with an SAP object (for example, Customer DEBI-US51).

**Classification System**

The **class type 048** (object links to documents) is supported in the standard SAP system for classifying object links for document management.

In the classification system you must:

- Create the characteristics that are to be used to characterize the object link
- Create the class for class type 048 (object links to documents) and assign the characteristics

## Features

You can enter **one** class for each document - SAP object link (for example, customer DEBI-US51). Multiple classification is not supported.

## Activities

1. In the **Basic data** screen choose the tab page for the SAP object that has the additional functions activated, for example, customer
2. Select the object (for example, customer DEBI-US51) that you want to classify the link for.
3. Select **(Classification****).**

   You see the **Classification** screen.
4. Enter the required class data.
5. You display the characteristics of the class by double-clicking on the class in the lower area of the screen.
6. Enter values for the characteristics.
7. Go back.
8. Save your entries on the **Basic data** screen.
