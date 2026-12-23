# Message Template
Source: https://help.sap.com/docs/ABAP_PLATFORM_NEW/a602ff71a47c441bb3000504ec938fea/4f3cf636b4d51a5be10000000a42189e.html?locale=en-US&version=202510.001

## Use

A message defines how the message that the user receives is structured. The message template contains a URL to a BSP application (Business Server Page). This creates the messages. You can define separate BSP applications and specify them in the message template (see also:
[Changing the Message Layout](578-changing-the-message-layout.md)).

When you assign a message template to a category, you can define your own message template for each level of granularity and delivery type (see also:
[Granularity of Messages](565-granularity-of-messages.md)). You can also use the same message template for different levels of granularity and delivery types.

## Activities

1. To define your own message template, navigate to the
   **Message Template** screen:

   1. In the toolbar, choose
      **New Entries**.
   2. Enter the name of a message template.
   3. Specify the relative URL for the required BSP application and the handler class.
2. On the
   **Assigned Message Template** screen, assign the message template to the required category.

   You can assign your own message template for each
   [delivery type](563-delivery-type.md) and level of granularity.

   1. In the
      **Customer Namespace** column, enter either Z or Y.
   2. Select your message template.

The specified message template overrides the standard message template shipped by SAP.
