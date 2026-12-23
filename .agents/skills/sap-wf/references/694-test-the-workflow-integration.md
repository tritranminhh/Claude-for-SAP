# Test the Workflow Integration
Source: https://help.sap.com/docs/ABAP_PLATFORM_NEW/a602ff71a47c441bb3000504ec938fea/17411fc74030435d915153b0879923ba.html?locale=en-US&version=202510.001

Check whether the configuration for the workflow integration is set up correctly.

## Prerequisites

The authorization object S\_CPWFMON is assigned to your user role and its ACTVT value is set to `03`.

## Procedure

1. Define a workflow:
   1. Model a workflow as described in [Developing Applications with Workflow Capability](https://help.sap.com/docs/ABAP_PLATFORM_NEW/a602ff71a47c441bb3000504ec938fea/f85276c5069a429fa37d1cd352785c25.html?locale=en-US&version=202510.001).
   2. Update the `workflow capability` instance with necessary
      scopes.

      To set these scopes, either install a new service interface with all required scopes or update an existing service
      interface. To do the update, you have to use the command line interface as there’s no user interface available. For
      more information, see [update-service - Cloud Foundry CLI](http://cli.cloudfoundry.org/en-US/cf/update-service.htmlhttp://cli.cloudfoundry.org/en-US/cf/update-service.html).
2. In the **ABAP: Programm Execution** transaction (`SA38`), enter the report
   `RSWF_CPWF_API` in the **Program** field.
3. Choose **Execute** (`F8`).
4. In the **CP WF Integration API Tester** screen, enter the following data:

   | Field | Data |
   | --- | --- |
   | **Consumer Type** | From the dropdown, select the consumer type that you’ve activated before. |
   | **Workflow Definition ID** | Enter the ID of the `workflow capability within the SAP Workflow Management service` that you want to start. You can display the workflow properties in the workflow editor, see [Define Workflows](https://help.sap.com/docs/ABAP_PLATFORM_NEW/a602ff71a47c441bb3000504ec938fea/f85276c5069a429fa37d1cd352785c25.html?locale=en-US&version=202510.001). |
   | **Actions** | Select **Start Workflow**. |
5. Choose **Execute** (`F8`).

   A message with a CPWF Handle is displayed.
6. Monitor the result of the `workflow capability` using transaction
   `SWF_CPWF_MON`.
