# Engineering Change Requests (ECRs)
Source: https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/1317b7d3a93c4763a041b49532666fd7/75f8eb52cccb9872e10000000a4450e5.html?locale=en-US&version=2025.001

## Use

> **Note**
>
> This section is relevant only for document management (DM) on the SAP GUI. It is not relevant for document management on the PLM Web UI.

An engineering change request controls the change processes for chosen change objects (for example, BOMs, routings, and documents) according to a predefined change type. For example, the sequence of change functions is determined by an internally defined status network (system status) and the user status (if one exists).

## Prerequisites

You have created an engineering change request that supports document processing.

Creating an engineering change request means creating an engineering change master with reference to a change type (for more information, see the SAP Library
**Engineering Change Management (LO-ECH))**.

## Process

The change process with reference to a change request occurs in the following processes:

- [Changing a Document with an ECR](289-changing-a-document-with-an-ecr.md)
- [Checking a Document and Converting an ECR](290-checking-a-document-and-converting-an-ecr.md)
- [Changing a Document and Completing an ECO](291-changing-a-document-and-completing-an-eco.md)

The following graphic shows the change process from the creation of an engineering change request to the released change status. You cannot process the document until you have converted the engineering change request (ECR) to an engineering change order (ECO).

![diagram](images/288-engineering-change-requests-ecrs-img1.png)
