# Defining the Message Structure
Source: https://help.sap.com/docs/ABAP_PLATFORM_NEW/a602ff71a47c441bb3000504ec938fea/4f3b01585cc018c8e10000000a42189e.html?locale=en-US&version=202510.001

## Context

You can define whether multiple notifications are to be grouped together in one message or whether a separate message is to be created for each notification. By grouping notifications together you can reduce the number of mail messages that each user receives, for example.

To define the message structure, in the subscription, specify the required granularity. The granularity also determines whether the work items can displayed or executed from within the message (see also:
[Granularity and Message Structure](552-granularity-and-message-structure.md)).

## Procedure



1. Create a subscription in the administration application.
2. On the
   **Message** tab page, choose the required granularity and make the required selections for displaying and executing work items (see also:
   [Displaying or Executing Work Items from Within a Message](574-executing-or-displaying-work-items-from-within-a-message.md)).
