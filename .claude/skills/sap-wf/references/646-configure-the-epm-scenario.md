# Configure the EPM Scenario
Source: https://help.sap.com/docs/ABAP_PLATFORM_NEW/a602ff71a47c441bb3000504ec938fea/3beaa05689864ac2a65858cd2379ffad.html?locale=en-US&version=202510.001

This is to provide information how to configure the EPM scenario for SAP Business
Workflow.

## Context

You have to perform the following steps to enable the EPM scenario to run on your
system:

## Procedure

1. Go to transaction `/IWFND/MAINT\_SERVICE`, and check
   the registration and activation of the required OData services.
2. Go to transaction `SM30` and check the
   alias properties in view
   `/IWFND/V\_DFSYAL`.

   | OData Service | Required Alias | Service | Required Software Version |
   | --- | --- | --- | --- |
   | TASKPROCESSING | LOCAL\_TGW | My Inbox | `/IWPGW/BWF` |
   | SWF\_FLEX\_DEF\_SRV | LOCAL | Manage Workflows | `DEFAULT` |
   | S\_EPM\_WF\_PO\_WRAPPER\_SRV | LOCAL\_<SID>   > **Note** > > **Note** Maintain target SID and client for proper alias > resolution. | Annotation-based task UI (the user interface of the "approve purchase order" task) | `DEFAULT` |
3. Activate the workflow senario WS77400640.

   Navigate to the implementation guide: **SAP NetWeaver Implementation Guide** → **Application Server** → **Business Management** → **SAP Business Workflow** → **Flexible Workflow**.
4. Go to transaction `SWDD\_SCENARIO` and
   activate the start event of the scenario editor.For more information, see [Scenario Editor](323-scenario-editor.md "The scenario editor is the modeling environment for the workflow developer to flexibly model and thus prepare an environment for the Business Process Specialist to create workflows with the Manage Workflows app.").
5. Maintain task names and decision options for:

   | Workflow | Step | Description | Decision Text/Nature |
   | --- | --- | --- | --- |
   | WS77400640 | 0000000010 | Approve Purchase Order | 1. Approve/POSITIVE 2. Reject/NEGATIVE |

   Navigate to the implementation guide: **SAP NetWeaver Implementation Guide** → **SAP Gateway Service Enablement** → **Content** → **Workflow Settings** → **Maintain Task Names and Decision Options**.

## Next Steps

The configuration steps for maintaining transaction SWFVISU are shipped via transports and are
thus not necessary.

For more information, navigate to the implementation guide: **SAP NetWeaver Implementation Guide** → **Application Server** → **Business Management** → **SAP Business Workflow** → **Visualization of SAP Business Workflow Metadata** → **Client-Wide Configuration**.
