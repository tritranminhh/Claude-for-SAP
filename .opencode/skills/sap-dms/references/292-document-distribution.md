# Document Distribution
Source: https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/1317b7d3a93c4763a041b49532666fd7/db53c5526b85bf66e10000000a441470.html?locale=en-US&version=2025.001

## Use

> **Note**
>
> This section of the documentation is relevant only for document management (DM) on the SAP GUI. It is not relevant for DM on the PLM Web UI.

You can use document distribution to distribute documents that are managed in the document management system (DMS) either manually or automatically. This means that you can distribute the most current document data to internal employees or external companies, for example, either simply as information, or to be processed further.

## Implementation Considerations

You can only use all functions if you are using further SAP components, such as:

- Document Management System (DMS)
- SAP Business Workflow
- SAPoffice
- SAPconnect interface
- Computing Center Management System (Spool System)

## Integration

You can only distribute documents that are maintained in the document management system using document distribution. All SAPoffice recipient types can also receive documents via document distribution.

You can call the document distribution functions from the **Document Management** menu, under **Environment** → **Document distribution.**.

You make settings in Customizing for the **Document Management System** under **Document** **distribution**.

## Features

Document distribution covers the following functions:

- **Recipient Management**

  You define who should receive the documents in the recipient list.
- **Creating and Processing Distribution Orders**

  You distribute the documents by making a distribution order. You control how the distribution takes place with a distribution type. All the distribution steps are controlled by SAP Business Workflow.
- **Monitoring Distribution Orders**

  The distribution steps that you make to send a document to the recipients are documented in the distribution log.

## Constraints

You can distribute single documents. In the case of document structures, the lower-level documents are not distributed automatically. You can copy these documents individually to the recipient list by using the Product Structure Browser, for example.

You can only distribute the documents using a distribution order that is created either manually or by a defined event (SAP Business Workflow). You cannot distribute documents automatically just for a set period of time (for example, subscription).
