# Enable Email Notifications
Source: https://help.sap.com/docs/ABAP_PLATFORM_NEW/a602ff71a47c441bb3000504ec938fea/3be2447b0c654c25b2f402af57d3e582.html?locale=en-US&version=202510.001

The e-mail notification configuration options (see [Configure Email Notifications](https://help.sap.com/docs/ABAP_PLATFORM_NEW/a602ff71a47c441bb3000504ec938fea/dbaacfbbdbf34cbc87b74f8673b6b096.html?locale=en-US&version=202510.001 "Email notifications are relevant in several workflow related use cases.")) for a workflow modeler depend on the
workflow scenario configuration.

The scenario developer needs to provide e-mail templates, which are based on SAP S/4HANA output
management. During workflow execution time the e-mail template will be enriched with
process and business object data by using a CDS which is also configured in the
scenario. It is also supported to include a link to the instance UI within the
email.

The following use cases can be enabled:

| Use Case | Description |
| --- | --- |
| Workflow Restart | Analog to cancel a notification will be sent while conditional restart. |
| Workflow End | At the end of the workflow, the initiator shall be informed about the overall result of the approval. Here Workflow Outcomes and Result Callback must be defined. |
| Workflow Cancellation | A notification will be sent in case a workflow was canceled. |
| Step Deadline | When a deadline is reached, the step is marked as Overdue. Before the step is overdue, you can notify the agents assigned to the task, so they get a chance to process the activity in time. When a deadline of 0 time units is defined, a notification is sent upon creation of the work item. |
| Exception Step Deadline | Analog to Step Deadline but the template is used for steps for exception handling only. |

The steps to enable email notifications for a workflow scenario are:

1. Create a CDS View for the variables in the template
2. Define outcome of a workflow instance
3. Create an email template
4. Assign the email template to the scenario

## Create a CDS View for Variables in the Template

Before a template can be assigned to a workflow scenario, it is necessary to provide a CDS
View that will be used by SAP S/4HANA to enrich the e-mail template with business
object and workflow task values at runtime. The view has to be created with ABAP
Development Tools (ADT). The key field of the provided consumption CDS view must be
named WorkflowTaskInternalID.

It is recommended to use the view `I_WORKFLOWSTATUSOVERVIEW` in your
CDS if you are building it for notifcations related to the workflow instance.

If you want to join data from the business object (BO) related to the workflow, this can be
achieved by joining BO related views via the `SAPBUSINESSOBJECTNODEKEY...`fields

It is recommended to use the view `I_WORKFLOWSTATUSDETAILS` in your
CDS if you are building it for notifcations related to a task instance. You may need
to join the `I_WORKFLOWSTATUSOVERVIEW` via the field
WorkflowInternalID.

> **Note**
>
> If the CDS view is extended, this should only happen in a compatible way to
> prevent problems with templates that are already used in workflow
> definitions.

## Create a Predelivered Email Template

Before an SAP S/4HANA output management, management e-mail template can be assigned to a
workflow scenario it needs to be created via transaction SE80 (Create → Others→
Email Template). The created template should be in the same package in which your
workflow scenario is stored. The CDS created in the previous step should be assigned
to the template. By that the fields from the view are available as variables that
can be used in the definition of the email template and body.

The application developer can create one or more e-mail templates that are based on
the provided CDS view. The subject and body of the e-mail are enriched with data
exposed by the provided CDS view at runtime. The content of the provided template is
a proposal that the customer copies and adapts. The content of the template should
match the chosen use case.

The created mail template is flagged as predelivered and can
be shipped to the customer.

## Assign E-Mail Templates in Scenario Editor

Open the Email Templates section in the of the workflow
scenario in the scenario editor. Use the wizard button and follow the guidance to
create a new entry.

Alternatively, choose **Create**. Provide a unique name, choose a
use case and then select the prerequisite e-mail template via F4-value-help. CDS
view, short text and description will be taken over if not yet maintained in the
popup.

> **Note**
>
> This assigns an e-mail template to a scenario and a use case. You can re-use a template for
> various use cases in different scenarios as long as the content fits. Ensure
> that you transport the email templates with the scenario.
> The predelivered templates will not be shown in the **Manage
> Workflows** app. Only the copies of a predelivered template
> will be shown

## Allowing Workflow End Notifications

In case of workflow end notifications, the possible results of the workflow instances need to
be defined by creating possible workflow outcomes and implementing the callback
`if_swf_flex_ifs_run_appl~result_callback` to define the actual.

### Defining Workflow Outcomes

It is possible to use different templates per workflow outcome, for example, you
can offer one template for the workflow result Approved
and another one for Rejected.

Workflow outcomes are defined in the process data tab of the Scenario Editor
(`SWDD_SCENARIO`) on the **Process Data**
tab. An outcome consists of the ID, a nature, the subject and a description.
Analog to step outcomes you can set a nature for each outcome. The subject is
the text that the business process expert will see in the **Manage
Workflows** app when configuring the mail notification.

### Result callback

At runtime the `if_swf_flex_ifs_run_appl~result_callback` can be
used to determine which of the defined outcomes is the actual result of the
workflow instance.

> **Note**
>
> **Sample Code**
> Leave request
> approval:
> ```
> METHOD if_swf_flex_ifs_run_appl~result_callback.
>...
> "--- example implementation ---
> if ls_result-nature EQ if_swf_flex_run_result=>c_nature_positive.
> ev_outcome = 'leaveRequestApproved'.
> endif.
> ENDMETHOD.
> ```
