# Authorization Management
Source: https://help.sap.com/docs/ABAP_PLATFORM_NEW/a602ff71a47c441bb3000504ec938fea/4f2511a78bfb18c4e10000000a421937.html?locale=en-US&version=202510.001

## Use

The authorizations are maintained in authorization management. You
[create roles there](https://help.sap.com/docs/ABAP_PLATFORM_NEW/a602ff71a47c441bb3000504ec938fea/526714b6439b11d1896f0000e8322d00.html?locale=en-US&version=202510.001), which contain the individual authorizations. There are
roles,
authorization profiles, and
authorization objects specifically for
**SAP Business Workflow**. These can be used for creating your own roles.

For more information, see
[BC - Users and Roles](https://help.sap.com/docs/ABAP_PLATFORM_NEW/a602ff71a47c441bb3000504ec938fea/4f49ac8f67502893e10000000a42189b.html?locale=en-US&version=202510.001).

You can also use the structural authorization check in Organizational Management.

## Activities

You should use roles for allocating authorizations. The following roles are available:

|  |  |  |
| --- | --- | --- |
| **Role** | **Technical name** | **Explanation** |
| User for communication, workflow, appointments, etc. | SAP\_BC\_SRV\_USER | Authorizations for a [workflow agent](521-workflow-agent.md) and basic authorizations for all workflow participants |
| Business Workflow implementation team | SAP\_BC\_BMT\_WFM\_PROCESS | Authorizations for a [process consultant](08-process-consultant.md) |
| Business Workflow developer | SAP\_BC\_BMT\_WFM\_DEVELOPER | Authorizations for a [workflow developer](122-workflow-developer.md) |
| Business Workflow administrator | SAP\_BC\_BMT\_WFM\_ADMIN | Authorizations for a [workflow system administrator](122-workflow-developer.md) |
| Business Workflow process controller | SAP\_BC\_BMT\_WFM\_CONTROLLER | Authorizations for a [process controller](116-process-controller.md) |

**Structural authorizations**

You can use the structural authorizations in Organizational Management to perform an additional, client-specific authorization check for displaying and processing Organizational Management objects (for example, task or multistep task as cover for workflow). You can specify which Organizational Management objects individual SAP System users can process in which clients.

> **Note**
>
> **Example**
> Since workflows are cross-client, they can normally be processed by all authorized users. You can use structural authorizations to restrict workflows (or the underlying multistep tasks) so that they can only be processed in certain clients.

For more information, see the
**SAP Business Workflow** IMG,
**SAP Web Application Server** → **SAP Business Workflow** → **Business Management** → **Authorizations** → **Structural Authorizations Create Authorization Profile** and
**....** → **Assign Authorization Profile to Users**.
