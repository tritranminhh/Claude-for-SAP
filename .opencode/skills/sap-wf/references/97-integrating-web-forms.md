# Integrating Web Forms
Source: https://help.sap.com/docs/ABAP_PLATFORM_NEW/a602ff71a47c441bb3000504ec938fea/4f14f704c64f411be10000000a42189d.html?locale=en-US&version=202510.001

## Use

Web forms allow users to communicate with the SAP System using the Internet by means of their Web browser. Using the Web forms you can

- Start workflows ([Starting Workflows with Web Forms](98-starting-workflows-with-web-forms.md))
- Process work items ([Processing Work Items as a Web Form](104-processing-work-items-as-a-web-form.md))

## Integration

In addition to the web forms, you can also define and edit forms in the Workflow Builder that are based on structures in the workflow container.

## Prerequisites

To be able to use this technology, you must have configured an Internet Transaction Server (ITS).

## Features

To implement web forms, generate a web transaction for a task or a workflow and create an ITS Service for this in the Object Navigator. This ITS service consists of HTML templates (among other things) that can then be revised.
