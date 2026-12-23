# Enhancing Workflows with Ad Hoc Anchors
Source: https://help.sap.com/docs/ABAP_PLATFORM_NEW/a602ff71a47c441bb3000504ec938fea/4f37152bf5d95541e10000000a421937.html?locale=en-US&version=202510.001

## Use

You can extend a workflow at runtime by adding steps of the type ad hoc anchor when defining your workflow definition.

At runtime, a user who is authorized to call the graphical workflow log of the workflow can replace the ad hoc anchor steps with one of the workflows added. The executed workflow is thus extended by the steps of the selected workflow definition.

## Procedure

**At definition time**

1. Create an ad hoc anchor at the point in your workflow definition where the user can extend the definition at runtime.
2. Enter the workflows in the ad hoc anchor that could potentially be executed instead of the ad hoc anchor. For more information, see
   [Maintaining Ad Hoc Anchors](321-ad-hoc-anchor.md).

**At runtime**

1. Go to the graphical workflow log of the workflow that you want to extend. You can only carry out an extension if the execution of the workflow has not yet reached the ad hoc anchor step.
2. Select the ad hoc anchor that you want to replace with an added workflow, and choose
.

   The
   **Choose Task** dialog box appears.
3. Select a workflow by double-clicking.

   The ad hoc anchor is replaced by the steps of the inserted workflow.
