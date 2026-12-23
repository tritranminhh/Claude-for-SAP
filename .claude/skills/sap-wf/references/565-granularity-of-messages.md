# Granularity of Messages
Source: https://help.sap.com/docs/ABAP_PLATFORM_NEW/a602ff71a47c441bb3000504ec938fea/4f3bfcf05cc018c8e10000000a42189e.html?locale=en-US&version=202510.001

## Use

The granularity of messages enables you to define how many notifications each message contains (see also:
[Granularity and Message Structure](552-granularity-and-message-structure.md)).

## Activities

You define the level of granularity by specifying the following:

- Define whether collective messages are permitted for the category, and if so, which (see also:
  [Category](555-category.md)).
- Define the required level of granularity when you assign the message template to the category and in the subscription basic data (see also:
  [Message Template](556-message-template.md) and
  [Subscriptions](557-subscription.md)).

The following table shows the possible input combinations for
**Collective Message** and
**Granularity**:

|  |  |
| --- | --- |
| **Collective Message Field**  **(Category)** | **Granularity Field**  **(Assigned message template or subscription)** |
| Collective message not supported | One message per notification |
| Grouping within the same category permitted | One message per category  One message per notification |
| Grouping with other categories permitted | One message per category  One message contains multiple notifications  One message per notification |
