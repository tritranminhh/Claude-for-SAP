# Maintaining Views
Source: https://help.sap.com/docs/ABAP_PLATFORM_NEW/a602ff71a47c441bb3000504ec938fea/4f28c2c9438c2697e10000000a42189e.html?locale=en-US&version=202510.001

## Prerequisites

A
[view](58-views.md) is always based on an
[evaluation path](58-views.md). This evaluation path describes which relationships are traced from the user who wants to adopt the view to the users whose Business Workplaces can be viewed.

You can use one of the evaluation paths available in the system. If there are no suitable evaluation paths, you can
[define an evaluation path](619-maintaining-evaluation-paths.md) of your own.

> **Caution**
>
> Different views can only be maintained as a customer setting.

## Procedure



1. To call table maintenance for views, choose
   **Tools** → **Business Workflow** → **Development** → **Definition Tools** → **Worklist Client** → **Maintain Views**.

   This displays the screen
   **Change View "View for Maintaining Views": Overview**.

   > **Note**
   >
   > Maintaining
   > **views** is an activity that is described in the Implementation Guide and can be performed in Customizing.
2. Create a new view. To do this, choose the function
   **New Entries**.
3. Assign a unique name to the view.
4. Specify an
   **evaluation path**.
5. Describe the view with a long text.
6. Specify a
   **start evaluation path**.

   This is an optional selection. The start evaluation path is used to get an initial selection of objects, which is then evaluated further via the first evaluation path.
7. Choose
   **Save**.
