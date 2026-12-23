# Cancellation for Rule Resolution Without Result
Source: https://help.sap.com/docs/ABAP_PLATFORM_NEW/a602ff71a47c441bb3000504ec938fea/4eebac1c0d3e57e0e10000000a421bc1.html?locale=en-US&version=202510.001

## Definition

Indicator that determines how the system reacts if rule resolution fails to produce a result.

## Use

It is possible that rule resolution fails to find a valid user. Then rule resolution triggers the exception
`NOBODY_FOUND`, or returns an empty table.

If the indicator is set, the system gives the corresponding work item the status
**Error**.

If this indicator is not set, all Possible Agents of the work item become Recipients.

The error situation is recorded in the workflow log.

> **Note**
>
> **Example**
> Rule resolution is used to distribute invoices to various buyers at your enterprise. Only Mr. Miller can execute this work item if the invoice amount exceeds $5,000. If you set the
> **Cancellation for rule resolution without result** indicator, and if rule resolution fails to find an agent for an invoice that exceeds $5,000, the workflow is cancelled. Only the system administrator for workflow can restart it. If you do not set the
> **Cancellation for rule resolution without result** indicator, and if rule resolution fails to find an agent for an invoice that exceeds $5,000, all buyers can process the invoice.
