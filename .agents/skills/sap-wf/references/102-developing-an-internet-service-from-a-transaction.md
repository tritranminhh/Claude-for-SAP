# Developing an Internet Service from a Transaction
Source: https://help.sap.com/docs/ABAP_PLATFORM_NEW/a602ff71a47c441bb3000504ec938fea/4f14f78dc64f411be10000000a42189d.html?locale=en-US&version=202510.001

## Prerequisites

- You have created a Web transaction from a task or a workflow, as described in the previous steps.
- You know the task/workflow and the name of the transaction with the associated module pool. If you do not know the transaction and module pool, you can find out their names from the definition of the single or multiple step tasks by choosing
  **Goto** → **Web Transaction**.

## Procedure



1. Call the
   Object Navigator. For more information on operation, see
   [Object Navigator](https://help.sap.com/docs/ABAP_PLATFORM_NEW/a602ff71a47c441bb3000504ec938fea/efd94b7bebf811d295b100a0c94260a5.html?locale=en-US&version=202510.001).
2. Generate an
   Internet Service. Also choose
. Change to the tab page
   **Web objects**, select
   **ITS Service**, and choose
.

   The
   **Web Application Builder: Create Internet Service** dialog box is displayed.
3. Enter the task ID for the name of the Internet service, select Easy Web transaction, enter the code of the Web transaction generated as the transaction code, and choose
   **Continue**.

   > **Note**
   >
   > **Example**
   > If you have generated a Web transaction for the workflow
   > `WS12345678` and have defined
   > `AB` as the namepsace template, then the generated web transaction has the transaction code
   > `YABWS12345678H`. Enter
   > `WS12345678` in the
   > **Internet Service** field and
   > `YABWS12345678H` in the
   > **Transaction Code** field.
4. Save the Internet service in the same package as the Web transaction.

   > **Note**
   >
   > For more information, see
   > [Creating an Internet Service](https://help.sap.com/docs/ABAP_PLATFORM_NEW/a602ff71a47c441bb3000504ec938fea/4c50e8f5303d6f84e10000000a42189e.html?locale=en-US&version=202510.001).
   > The
   > **Web Application Builder: Change Internet Service** screen is displayed.
5. Enter a short text for the Internet service on the properties tab page. You can define additional parameters on the parameter tab page. Here you should at least select the
   `~LOGIN` and
   `~PASSWORD` parameters. Use the F4 possible entries for parameter input.
6. If the Internet service that you just created is not displayed in the object lists selection, select it there.

   Theme 99 is displayed in the object service for your Internet Service. All
   HTML Templates are assigned to a theme.
7. Create an HTML template for each screen of your web transaction. Select the Internet service in the object list, and choose
   **Create** → **Template** in the context menu.

   The
   **Web Application Builder: Create HTML Template** dialog box is displayed. If necessary, enter
   `99` in
   **Theme**, select
   **Generate HTML from screen**, and enter the
   **number of the screen** for which you want to generate an HTML template in Screen number. Choose
   `HTML Business` as
   **Generation Style**. Repeat the procedure for all screens of the web transaction (50, 100, 150, and 200). For more information, see
   [Creating HTML Templates](https://help.sap.com/docs/ABAP_PLATFORM_NEW/a602ff71a47c441bb3000504ec938fea/4c51a9e896056f83e10000000a42189e.html?locale=en-US&version=202510.001).
8. Revise the HTML templates. For more information, see
   [Extending HTML Templates](https://help.sap.com/docs/ABAP_PLATFORM_NEW/a602ff71a47c441bb3000504ec938fea/4c51289d36df1165e10000000a42189c.html?locale=en-US&version=202510.001) and
   [Generating HTML Templates](https://help.sap.com/docs/ABAP_PLATFORM_NEW/a602ff71a47c441bb3000504ec938fea/4c51289d36df1165e10000000a42189c.html?locale=en-US&version=202510.001).
9. Publish the Internet Service on the requested instance(s) of the
   Internet Transaction Server. For more information, see
   [Publishing a Service](https://help.sap.com/docs/ABAP_PLATFORM_NEW/a602ff71a47c441bb3000504ec938fea/4c52a636550235b9e10000000a42189c.html?locale=en-US&version=202510.001).

## Results

All of the files required by this service have been copied to your ITS server and, therefore, can be called when necessary.
