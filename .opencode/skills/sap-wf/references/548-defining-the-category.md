# Defining the Category
Source: https://help.sap.com/docs/ABAP_PLATFORM_NEW/a602ff71a47c441bb3000504ec938fea/4f3cef35944e2b93e10000000a42189e.html?locale=en-US&version=202510.001

## Use

The category forms the basis of a subscription. If you want to define separate subscriptions for the work items of particular tasks, you must first define a corresponding category. You specify the category in the relevant selection. The selected work items are then assigned to this category. You can then define the required subscriptions for the category. This enables you, for example, to define that the notifications for particular work items are sent by SMS while the others are sent by e-mail. SAP ships a default category.

If later you want to use the same subscriptions for work items of other tasks, you do not need to modify each individual subscription. You only need to extend the selection or define a new selection, which assigns the additional work items to the category (see also:
[Selecting Further Work Items and Using Existing Subscriptions](569-selecting-more-work-items-and-using-existing-subscriptions.md)).

## Features

**Priority**

You can define the priority for a particular message. You have a choice of three priorities, which are provided by
**SAPoffice**:
**High**,
**Medium**,
**Low**. The effects of the different priorities and the way they are represented depend on the Groupware that you are using. If you choose priority 1 (
**High**) then the indicator
**deliver\_asap** is set for the message. This setting means that the message is sent immediately, without the send job needing to be triggered by
**SAPoffice**.
