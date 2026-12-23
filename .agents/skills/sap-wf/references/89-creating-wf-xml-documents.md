# Creating Wf-XML Documents
Source: https://help.sap.com/docs/ABAP_PLATFORM_NEW/a602ff71a47c441bb3000504ec938fea/4f3446830a7b5542e10000000a421937.html?locale=en-US&version=202510.001

## Use

The data exchange with other systems is performed with an XML document with the WebFlow function. The workflow system can automatically generate an XML document for the data to be transferred. Here, the following transfer formats are supported:

- Wf-XML of the Workflow Management Coalition in the beta version from 11.01.00 with the following modification:

  The operation `CreateProcessInstance` is used to start a Business Workflow.
- Wf-XML of the Workflow Management Coalition in version 1.0
- Wf-XML of the Workflow Management Coalition in the version 1.1 (final draft status from 26.10.2001 in the interoperability profile)
- SOAP standard 1.1 of W3C

## Features

The following Wf-XML documents are created automatically:

![diagram](images/89-creating-wf-xml-documents-img1.png)

**Wf-XML Document (1)**

The import parameters from the task container are used in creation. These are derived from the interface of the reference workflow of the Web activity.

The import parameter data of the task container is written into the Wf-XML document. The following content is transferred depending on the data type reference:

| Data Type Reference | Content Transferred |
| --- | --- |
| ABAP Dictionary | All Data |
| Object reference to `XML_DOC` | XML document that is referred to is triggered and completely transferred |
| Other object reference | Not supported |

> **Note**
>
> Multiline import parameters are not supported.

Within the Wf-XML document the data from a container element is stored in separate areas denoted using `<container_element_ID>` data `</container_element_ID>`. The assignment of the data to the individual areas is made on the basis of name parity. When an SAP System receives a Wf-XML document that is to start or continue a workflow, the data from the individual sections of the Wf-XML document is assigned to container elements in the workflow container on the basis of name parity as well. For an example of a generated Wf-XML document (1), refer to number 1 in [Examples of Created Wf-XML Documents](90-examples-of-generated-wf-xml-documents.md).

If the indicator **Wait for Feedback** is set within the Web activity, the URL to which the Wf-XML response document (3) from system **B** is to be sent is written into the Wf-XML document (1) under `<ObserverKey>`. This ensures that the Wf-XML response document (3) can be evaluated by the Web activity. The [Web server must be defined](591-defining-the-web-server.md) for the URL to be created.

**http reply (2)**

If SAP System **B** receives a Wf-XML document, it sends an http reply (2) in the form of an XML document. This confirms the start of the workflow. For an example of an http reply (2), refer to number 2 [Examples of Created Wf-XML Documents](90-examples-of-generated-wf-xml-documents.md).

**Wf-XML Response Document (3)**

The SAP system **B** sends a Wf-XML response document (3) when the workflow is complete. The export parameters of the workflow are written in the relevant areas of the Wf-XML response document (3) as with the import parameters when the call is made. For an example of a generated Wf-XML response document (3), refer to number 3 [Examples of Created Wf-XML Documents](90-examples-of-generated-wf-xml-documents.md). This happens regardless of whether or not SAP system **A** has evaluated this Wf-XML response document.

**Additional Wf-XML documents**

If version 1.0 or above is used as the transfer format, then SAP system **A** can still influence workflow **B** after the end of the initial Web activity. The Wf-XML documents needed are created automatically by the WebFlow function.

If Wf-XML with version 1.1 and higher is used as the transfer format, both SAP system **A** and SAP system **B** can send notifications with data to the relevant partner.

## Activities

The system creates the Wf-XML document automatically if you choose a Wf-XML transfer format in the Web activity. You will find the XML documents created in the work item display of the Web work item.

If a Wf-XML document was to start a workflow in your system but this has failed, you can find and display the Wf-XML document using the report [Displaying XML Documents](590-displaying-xml-documents.md).
