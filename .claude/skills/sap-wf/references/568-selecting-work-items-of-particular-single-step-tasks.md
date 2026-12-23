# Selecting Work Items of Particular Single-Step Tasks
Source: https://help.sap.com/docs/ABAP_PLATFORM_NEW/a602ff71a47c441bb3000504ec938fea/4f3c2af954d72e4fe10000000a42189e.html?locale=en-US&version=202510.001

## Prerequisites

You have created a category on the basis of which you can later define a subscription for delivering the notifications (see also:
[Defining the Category](548-defining-the-category.md)).

## Context

If you only want users to be notified about particular work items, specify the required single-step tasks in the selection. If users are only to be notified when a leave request has been approved, for example, specify the relevant single-step task in the selection.

## Procedure



1. Create a selection in the administration application (see also:
   [Defining the Selection](549-defining-the-selection.md)):

   - On the
     **Basic Data** tab page, select the category.
   - On the
     **Tasks** tab page, enter the single-step tasks whose work items are to be selected.
   - On the
     **Schedule** tab page, define the schedule for the selection.
2. Save the selection.
3. To ensure that the notifications are delivered, create a subscription that contains the relevant category (see also:
   [Defining Subscriptions](550-defining-subscriptions.md)).
