# Special Workflow Functions
Source: https://help.sap.com/docs/ABAP_PLATFORM_NEW/a602ff71a47c441bb3000504ec938fea/4f35e3bd46455540e10000000a421937.html?locale=en-US&version=202510.001

## Use

There are special workflow functions available for the following problems:

- You do not want to decide who executes specific steps until during the execution of a workflow.

  Use
  [Ad hoc agent assignment](91-ad-hoc-workflow.md).
- You want to execute additional steps during execution of a workflow.

  Use
  [Ad Hoc Enhancement of Workflows](94-enhancing-workflows-with-ad-hoc-anchors.md).
- You want to start a workflow in a different SAP system or in an external system from your workflow.

  Use the
  [WebFlow Function](88-webflow-function.md).
- You want your workflow to be started by a different SAP system or an external system.

  Use the
  [WebFlow Function](88-webflow-function.md).
- You want a user not involved in the execution to be able to create workflow attachments during execution of a workflow that everyone involved can read.

  Use a
  [Review Workflow](95-review-workflow.md).
- You want to enter data when starting a workflow manually.

  Use a
  [Form Workflow](95-review-workflow.md).
- You want to start a Web service from a workflow.

  Create a task for use in your workflows that
  [calls a Web service defined](110-using-web-services.md) in a Web Service Repository.
- You have a WSDL file that describes a Web Service that you want to use.

  Import the file directly to the
  [Web Service Repository](112-registering-web-service-definitions.md) of the workflow.
