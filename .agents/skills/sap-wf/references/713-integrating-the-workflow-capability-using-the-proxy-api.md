# Integrating the Workflow Capability Using the Proxy API
Source: https://help.sap.com/docs/ABAP_PLATFORM_NEW/a602ff71a47c441bb3000504ec938fea/b14f44e6de634565bc298e2deed23527.html?locale=en-US&version=202510.001

With this proxy API, you can start workflows of the `workflow capability within the SAP Workflow Management service`
out of your ABAP system.

The overall starting point is the class CL\_SWF\_CPWF\_API\_FACTORY. Once you have the API object of interface
IF\_SWF\_CPWF\_API, see the ABAP documentation on supported actions.

## Prerequisites

You've executed the integration steps. See [Integrating Workflow Capability](704-integrating-workflow-capability.md "You can integrate your ABAP environment with the workflow capability within the SAP Workflow Management service.").

**Cancel `Workflow Capability` Instances**

To register a running `workflow` instance for cancelation, use the
registerWorkflowCancel action using the command:

> **Note**
>
> **Sample Code**
> Example: EML Cancel
> ```
> MODIFY ENTITIES OF i_cpwf_inst
> ENTITY CPWFInstance
> EXECUTE registerWorkflowCancel
> FROM VALUE #( ( %key = '<a UUID which is mandatory for mass enabled callers>' ) ).
> ```

Note, that this action should be part of the interaction phase.

During the save sequence, the workflow instance is canceled in a background unit..
