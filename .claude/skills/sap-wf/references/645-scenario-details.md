# Scenario Details
Source: https://help.sap.com/docs/ABAP_PLATFORM_NEW/a602ff71a47c441bb3000504ec938fea/4ce3b43e8f414b97b4923e3525f62a78.html?locale=en-US&version=202510.001

This is to describe the technical details for implementing the EPM scenario: leading
object, steps, agent rules, conditions, and methods.

The scenario WS77400640 (short name SWX\_EPM\_POA) is provided with the following listed reusable
artifacts for modeling workflows in the **Manage Workflows** app.

For more information, see [Manage Workflows App](121-manage-workflows-app.md "This is to describe the SAP Fiori App: Manage Workflows.").

**Leading Object**

A purchase order instance is the leading object. It has to be passed when starting a workflow
instance via Workflow APIs.

> **Note**
>
> Alternatively, you can activate the start event CL\_SWX\_EPM\_PO.CREATED,
> so that when a purchase order is created, the event raised by the EPM BO listener is
> triggering the workflow instance.

**Steps**

- **approvePurchaseOrder** - based on the generic user decision task
  TS00008267 - possible outcomes are: Approved, Rejected, Rework Requested
- **reworkPurchaseOrder** - can be added as rework step

**Agent Rules**

|  | Custom PFAC rule | Function module | EPM organization model | Import parameter |
| --- | --- | --- | --- | --- |
| **workflowInitiator** |  |  |  |  |
| **managerOfCreator** | 77400147 (SWX\_EPM\_MGRE) | SWX\_EPM\_RULE\_MANAGER\_EMPLOYEE | First-level manager | LEVEL = 1 |
| **managerOfManager** | 77400147 (SWX\_EPM\_MGRE) | SWX\_EPM\_RULE\_MANAGER\_EMPLOYEE | Second-level manager | LEVEL = 2 |
| **managerOfITDepartment** | 77400148 (SWX\_EPM\_MGRD) | SWX\_EPM\_RULE\_MANAGER\_DEPT | Manager of organizational unit | DEPARTMENT = 'GLOBALIT' |
| **managerOfFinancials** | 77400148 (SWX\_EPM\_MGRD) | SWX\_EPM\_RULE\_MANAGER\_DEPT | Manager of organizational unit | DEPARTMENT = 'FINADM' |
| **ceo** | 77400148 (SWX\_EPM\_MGRD) | SWX\_EPM\_RULE\_MANAGER\_DEPT | Manager of organizational unit | DEPARTMENT = 'CEO' |

**Conditions**

|  | Description | Parameter | Type | Comment |
| --- | --- | --- | --- | --- |
| **netAmountExceeds** | Total amount of the purchase order exceeds a certain amount in EUR | AMOUNT | Integer | For currency conversion, see the Methods section below. |
| **containsProductCategory** | Purchase order contains an item of a certain product category | CATEGORY | String | Possible values from parameter CATEGORY in table SNWD\_PD\_CATGOS |
| **supplierIsInCountry** | Country of supplier | COUNTRY | String | ISO country code  Possible values from parameter COUNTRY in table SNWD\_AD |

**Callback Class**

`CL\_SWF\_EPM\_PO\_FLEX` implements the workflow callback
interface and provides additional functionality:

**Methods**

- **IF\_SWF\_FLEX\_RUN\_APPL=>MITIGATE\_START\_COND\_EVALUATION**

  This method is called when a scenario is triggered and no workflows are
  active/valid, or none of the workflows has a start condition that evaluates to
  true. In such a case, the purchase order shall be approved automatically, which
  is done using the EPM BO service facade by invoking the action
  Accept on the purchase order. In case the purchase order
  is no longer approval-relevant and the action Approve cannot
  be invoked, the purchase is not changed.
- **IF\_SWF\_FLEX\_RUN\_APPL=>RESULT\_CALLBACK**

  This method is called when a workflow is completed. Using the EPM BO service facade, it
  invokes the actions Accept and Reject on
  the leading purchase order instance, depending on the overall outcome of the
  workflow ("Approved" or "Rejected"). If none of the steps had a condition
  evaluating to true and no step has been executed (result
  **noOperation**), the purchase order shall be
  automatically approved. In either case, if the purchase order is no longer
  approval relevant and hence the actions cannot be invoked, the purchase order is
  not changed (but no error is raised). In case the actions cannot be executed due
  to lock conflicts, the callback is terminated with an exception. The workflow
  will result into the status "Error" and needs to be restarted manually (e.g. via
  transaction `SWI1` ) to retrigger the callback.
- **CONVERT\_CURRENCY**

  This method is called with the condition **netAmountExceeds**, to convert
  an amount from its original currency into a target currency - reads the exchange
  rates via the API `FM
  'READ\_EXCHANGE\_RATE'`
