# Handler Assignment
Source: https://help.sap.com/docs/ABAP_PLATFORM_NEW/a602ff71a47c441bb3000504ec938fea/4f32c1fa6d7418cbe10000000a42189e.html?locale=en-US&version=202510.001

## Use

If you have defined your own
[category](555-category.md), you define which single task steps this category is to be assigned to in the
**Handler Assignment** view. During the selection process, the specified category is assigned to the work items of this single task step. Furthermore, you can assign a mail
[message template](556-message-template.md) and your own handler class.

You can also define a mail message template for the work items of a particular single-step task. This enables you to define a different layout for these work items, without you having to define your own category.

## Activities

**Assign Single-Step Task for Category**

1. In the
   **Application Object Type** field, enter the single-step task for whose work items you want to define a category.
2. Select the category and the mail message template.
3. If you have defined your own handler class, specify it here:

   - **Handler for Notifications**: Defines the application to be used for displaying and executing work items, for example WebDynpro.
   - **Handler for Users**: Defines the way that e-mail addresses are determined, for example by using HR user management.

**Assigning Mail Message Templates for Single-Step Tasks**

1. Enter the single-step task in the
   **Application Object Type** field.
2. Select the required mail message template.
