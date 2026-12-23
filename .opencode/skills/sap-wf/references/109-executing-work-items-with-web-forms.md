# Executing Work Items with Web Forms
Source: https://help.sap.com/docs/ABAP_PLATFORM_NEW/a602ff71a47c441bb3000504ec938fea/4f14fb72c64f411be10000000a42189d.html?locale=en-US&version=202510.001

## Prerequisites

The workflow system has created a work item that represents the Web form task. This work item is displayed in the Business Workplace of its recipients.

## Procedure

To process this work item in the Web Workplace:

1. Open a Web browser.
2. Call the ITS service
   `BWSP` (
   **Web Workplace**).

   You can then process the work item from your Web Workplace.

   > **Note**
   >
   > The Web Workplace contains the same work items as the Business Workplace in the SAP System. In other words, you could also execute the work item in the SAP System.
   > However, processing then does
   > **not** take place with the Web form but with the Web transaction that was generated from the web form task.
