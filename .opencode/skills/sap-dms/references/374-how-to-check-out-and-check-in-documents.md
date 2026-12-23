# How to Check-Out and Check-In Documents
Source: https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/1317b7d3a93c4763a041b49532666fd7/0758a68ff1964471a8335213a1253a26.html?locale=en-US&version=2025.001

## Use

You can perform the Check-out and Check-in operations to edit your documents in the SAP Document Management Service, Application Option. If you
have checked-out a document by mistake, you can cancel the check-out operation. Following are the descriptions for these operations
and the steps to perform them:

- **Check Out**: Sets a lock on the document, indicating an intention to edit. The document is downloaded to
  the user’s workstation to be edited locally.
- **Check In**: Updates the content and releases the lock on the document, making it available for other
  users to edit.

  > **Note**
  >
  > If Microsoft Office is integrated, you can open an Office document and edit the document directly from your application window. Once you
  > have made your changes, you can save and close the document to automatically check-in the document.
- **Cancel Check Out**: Cancels the check-out operation, and the attachment is available for other users to
  edit.

## Procedure

1. Select a DMS file repository.

   The file repository is displayed with its respective folder information as maintained in SAP S/4HANA.
2. Navigate to the required folder inside the Public or Private folder.

   > **Note**
   >
   > The private folder is displayed only if it exists for the user.
3. To check-out a document:

   1. Select the document that you want to edit and click on **Manage Document** → **Check Out**.

      A message is displayed asking if you want to download the document.
   2. Click **Yes** to download and edit the document in your local system. Click **No** to check out the
      document without downloading it. You can then check in a different document from your local system.
4. To check-in the document:

   1. Select the checked-out document and click on **Manage Document** → **Check In**.

      The **Check In** dialog box is displayed.
   2. Browse and select the updated file.
   3. Enter relevant details in **Comments** and click **OK**.
5. To check-out and check-in an Office document where Microsoft Office is integrated:

   1. Select the document that you want to edit and click on **Manage Document** → **Check Out**.

      A message is displayed asking if you want to edit the document.
   2. Click **Yes** to open the file and edit the file directly from your browser window.

      - Make the required changes and save your file.
      - Once save is completed, close the document.

        The document is automatically checked in.
   3. Click **No** to download the file to your local system.

      - Make the required changes to the downloaded file and save it.
      - Select the checked-out file and click on **Manage Document** → **Check In**.

        The **Check In** dialog box is displayed.
      - Browse and select the updated file.
      - Enter relevant details in **Comments** and click **OK**.
6. To cancel the check-out operation:

   1. Select the checked-out file and click on **Manage Document** → **Cancel Check Out**.

      The check-out operation is canceled.

## Result

On checking-in, a new minor version of the file is created depending on the configuration. You
can view and download the older document versions by clicking on the
**Properties** icon (i). The document is modified accordingly
in SAP S/4HANA.
