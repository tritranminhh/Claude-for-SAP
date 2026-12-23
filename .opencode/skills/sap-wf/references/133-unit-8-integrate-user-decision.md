# Unit 8: Integrate User Decision
Source: https://help.sap.com/docs/ABAP_PLATFORM_NEW/a602ff71a47c441bb3000504ec938fea/4f34e003d46f17a6e10000000a42189d.html?locale=en-US&version=202510.001

## Use

In the previous units, you created a workflow whose definition contains two activities. These activities are based on two standard tasks that you created.

In this unit, you will add a user decision to your workflow definition.

With the user decision, the requester can decide to revise and resubmit the notification of absence if the head of department rejects it.

For more information, see [Maintenance of User Decisions](256-user-decisions.md) in the **SAP Business Workflow** documentation.

## Procedure

Start the Workflow Builder and open your workflow definition in change mode. Proceed as described in [Unit 7: Integrate Activity Step Type](131-unit-7-integrate-activity-step-type.md).

**Creating a user decision as a step in the workflow definition**

1. Choose under step type. The cursor changes shape.
2. Position the cursor on the **Undefined** step that follows the outcome notification of absence **Rejected** and click.

   By doing so, you add a **user decision** to your workflow definition. The step definition is shown in the right-hand part of the screen. The **Decision** tab is displayed.

Entering basic data for user decision

1. Enter `Your request was rejected by &. Revise?` in the **Title** field.

   This text is used as the title for the alternative decisions when the workflow is executed. The variable `&` is a placeholder for a parameter that is filled from the task container at runtime.
2. Choose the **F4 input help** in the **Parameter1** field.

   The **Expression for first parameter of user decision** dialog box is then displayed.
3. Choose the **Approver** container element by double-clicking it.

Entering alternative decisions

Define the alternative decisions. Enter the following texts:

|  |  |
| --- | --- |
| **Decision texts** | **Title** |
| `Decision: Revise request?` | `Revise Notification of Absence` |
| `Decision: Withdraw request?` | `Withdraw notification of absence` |

The **decision texts** you enter here appear as decision options on the screen that can be processed by the requester after their leave request has been rejected.

The descriptions are the terms used to describe the outcomes in the workflow definition.

Entering the agents responsible

Choose **Workflow initiator (expression)** under **Agents**.

The system enters the expression `&_WF_INITIATOR&` in the **Expression** field and in the input field beside the checkbox.

**Concluding the step definition**

1. Choose to check the step definition.
2. Choose to exit the step definition.
3. Choose to view the entire workflow definition in the workflow area on the screen.

   You can see that your workflow definition contains a user decision in the **Notification of absence rejected** branch. This has two outcomes whose branches converge again in the **Notification of absence rejected** branch. Each new branch contains an undefined step.
4. Choose.

   The workflow definition is checked, saved, and, provided it does not contain any errors, activated. The system displays a message if problems are encountered during the test.

## Result

You can now subject your workflow definition to another test.

## Next Steps

Go to unit [Third Test](134-third-test.md)
