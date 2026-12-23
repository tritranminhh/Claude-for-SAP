# Using Web Services
Source: https://help.sap.com/docs/ABAP_PLATFORM_NEW/a602ff71a47c441bb3000504ec938fea/4f38dd19bd13553fe10000000a421937.html?locale=en-US&version=202510.001

## Use

You can execute your own and external Web services from a workflow. These Web services can require a dialog with a user or be executed in the background. The execution of a Web service can take place asynchronously or synchronously. When execution is asynchronous, the Web service is called and the workflow system transfers a callback address to the Web service, to which the Web service can send a confirmation or a result after execution is completed. When execution is synchronous, the workflow system waits until the Web service sends a result. A Web service can either send just a confirmation that was executed, or also a result in the form of parameters.

The workflow system supports the following types of Web services:

| Type | Interaction | Result | Example |
| --- | --- | --- | --- |
| Dialog | Asynchronous | No | Search in a search engine |
| Dialog | Asynchronous | Yes | Reserving a hotel room |
| Background | Synchronous | Yes | Sending an SMS |
| Background | Asynchronous | Yes | Sending an SMS and waiting for a confirmation of receipt |

The entry
**No** in the result column means that the workflow system cannot process inbound result parameters of the Web service.

## Prerequisites

You must know the definition of the Web services that you want to use. You can either use Web services available in the Internet or in an intranet, or create Web services yourself in the SAP Web Application Server.

For example, you can create dialog orientated Web services as a
BSP application.

Web services that run in the background must support the
`IF_HTTP_EXTENSION` interface. For more information, see
[HTTP Request Handler](https://help.sap.com/docs/ABAP_PLATFORM_NEW/a602ff71a47c441bb3000504ec938fea/48cae8f3356c3254e10000000a42189b.html?locale=en-US&version=202510.001).

## Process

To be able to use Web services with the workflow system, you have to execute the following steps.

1. Prepare the workflow system to use Web services. This step must only be executed once. For more information, see
   [Configure Workflow System for the Use of Web Services](111-configuring-workflow-systems-for-using-web-services.md).
2. Registration of the Web services that you want to use in a Web service directory. You can register the Web service manually. For this, add the relevant URL of the Web service, its interface, and the port. Or you can also import this data from a WSDL file if you have this for the Web service. For more information, see
   [Register Web Service Definition](112-registering-web-service-definitions.md).
3. You can create a task for registered Web services that you can include in your workflow as an activity. The interface of the Web service is mapped in the task container. For more information, see
   [Using Web Services in Workflows](113-using-web-services-in-workflows.md).
