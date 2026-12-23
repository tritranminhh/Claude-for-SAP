# Starting Workflows or Tasks from Messages
Source: https://help.sap.com/docs/ABAP_PLATFORM_NEW/a602ff71a47c441bb3000504ec938fea/4f41f732dd89535be10000000a421937.html?locale=en-US&version=202510.001

## Use

Workflows or tasks can be started from message long texts.

If there are appropriate (target) elements in the workflow container or task container, the system passes the following data to the started workflow or started work item:

| Container element | Data Type Reference | Explanation |
| --- | --- | --- |
| `ARBGB` | `T100-ARBGB` | Message ID (application area, for example 'WO') |
| `MSGNR` | `T100-MSGNR` | Message number (for example '430') |
| `MSGTY` | `SYST-MSGTY` | Message type ('E', 'A', 'S', and so on) |
| `MSGV1` | `SYST-MSGV1` | Message variable 1 |
| `MSGV2` | `SYST-MSGV2` | Message variable 2 |
| `MSGV3` | `SYST-MSGV3` | Message variable 3 |
| `MSGV4` | `SYST-MSGV4` | Message variable 4 |
| `TEXT` | `T100-TEXT` | Message text in which the variables (&) are not replaced |
| `MESSAGE` | Without type, that is C(255) | Message text in which the variables are replaced |

This data is available in the container of the task started and can be used to control the process flow.

> **Note**
>
> **Example**
> An application document is incomplete. The application communicates this via a message.
> The **Start workflow** function is available to the user in the dialog box with the message long text. They can use it to start the linked workflow that will help solve the problem.

## Features

You are supported in the functions described below by a Workflow Wizard. Choose **Tools** → **Business Workflow** → **Development** → **Definition Tools** → **Wizard Create "Call Workflow from Message"**.

**How do you link a message to a workflow?**

To implement this functionality, you enter the assignment between task and message in table `T100W`. Maintenance of this table is client-specific.

If the message long text is displayed and an assignment is maintained, the function **Start workflow** is active and can be used to start the saved workflow or task.

**Workflow definition details**

It is important that you add the container elements described above to the container concerned (workflow container or task container). Otherwise, the information from the message cannot be evaluated in a meaningful way in the task or workflow started. At runtime, the system then fills the container elements with the relevant values from the message.

> **Caution**
>
> The object reference to the application object to which the error refers, is not directly available via the message variables as a rule.

> **Note**
>
> If you use the Workflow Wizard, the table entry is made and an empty workflow is created. The workflow container contains all the container elements listed above.

If the message variables are to contain the values of object key fields, the object reference must first be created within the workflow from these key fields. To do this, you must provide an appropriate instance-independent method with import parameters as shown in the following example (object method `Build`):

```
`BEGIN_METHOD BUILD CHANGING CONTAINER.
   DATA: KEYFIELD LIKE....
   SWC_GET_ELEMENT CONTAINER 'MSGV1' KEYFIELD.
   SWC_SET_OBJECTKEY KEYFIELD.
END_METHOD.`
```
