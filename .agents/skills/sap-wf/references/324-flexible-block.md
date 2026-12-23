# Flexible Block
Source: https://help.sap.com/docs/ABAP_PLATFORM_NEW/a602ff71a47c441bb3000504ec938fea/eeff853417574f99934d8774e4eae1bd.html?locale=en-US&version=202510.001

The flexible block is the central entry point for the modeling of flexible workflow scenarios, as it is the bracket around all
artifacts.

It is also the distinct difference to the modeling of SAP Business workflows in the workflow builder.

![diagram](images/324-flexible-block-img1.png)

You double-click on the flexible block icon, and the flexible block options are displayed in
the graphical model area of the scenario editor. Here, you have different tabs. On every
tab, you can create and maintain certain configurations, as described in the table
below:

Flexible Block Configurations

| Tabs | Actions |
| --- | --- |
| Process Data | Define the scenario name and main properties, for example, the leading object and events. |
| Control | Configure the callback classes and the pre-delivered content (a default workflow). |
| Activities | Define activities, that can be used by the business process expert to create workflows. |
| Conditions | Define conditions. |
| Agent Rule | Define agent rules. |
| Value Helps | Define value helps for the **User** or **Condition Parameter** selection. |
| Reference Times | Define the reference times that can be used for deadlines. |
| Email Templates | Configure email templates. |
| Deadline Actions | Actions that are started once the deadline has arrived. |
| Change Data | Displays the information who created and last modified the scenario. |
