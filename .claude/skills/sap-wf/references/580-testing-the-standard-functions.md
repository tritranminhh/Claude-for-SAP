# Testing the Standard Functions
Source: https://help.sap.com/docs/ABAP_PLATFORM_NEW/a602ff71a47c441bb3000504ec938fea/4f3c3309944e2b93e10000000a42189e.html?locale=en-US&version=202510.001

## Use

You have the option of testing the standard functions of the extended notifications. SAP ships the report SWN\_TEST\_VERI01 for this purpose.

## Features

The report starts the test Workflow WS77300 for the user who executes the report. The Workflow creates a work item that is used to notify the user. The system automatically creates an appropriate selection and subscription and then deletes them again automatically after the test.

## Activities

1. In the agent assignment for Workflow WS77300061, set the
   **General Task** property.
2. In the agent assignment for standard task TS77307918 set the
   **General Task** property.
3. Start the SWN\_TEST\_VERI01 report.

   Using the messages that the report produces you can determine whether the test was successful or not.
