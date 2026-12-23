# Configuring Allowlist
Source: https://help.sap.com/docs/ABAP_PLATFORM_NEW/a602ff71a47c441bb3000504ec938fea/c558b6d971674878a0cb1b21f5d5ac4c.html?locale=en-US&version=202510.001

Callback URLs of WebFlow Services are checked against an allowlist, so that only explicitly allowed URLs are processed. Allowlisting is
activated by default and should be further configured.

To configure the allowlisting, the following activities should be executed.

## Configuring Allowlist in Transaction SWPA

To explicitly enable or disable the allowlisting:

1. Open transaction SWPA.
2. Go to **Further Settings...** → **New Entries** from the toolbar.
3. Create a new entry with the following values:

   - Category: WORKFLOW
   - Parameter: SWF\_HTTP
   - Subparameter: ENABLE\_CALLBACK\_URL\_ALLOWLIST

   Set the current value according to your preference.

   To enable allowlisting set Current Value: X

   To
   disable allowlisting leave Current Value empty.

   For more information, refer the documentation for the mentioned
   parameter in transaction SWPA.

## Maintaining Allowed Callback URLs

The list of allowed callback URLs should be maintained via table maintenance using transaction SM30 for view
`V_SWFWSALLOW`.

1. Choose **New Entries** within the table maintenance.
2. Specify the URL patterns that are allowed.
3. Enable the active-flag for each entry, that shall be evaluated.

   If the active-flag is not
   set, the maintained entry is ignored.
4. Save your entries.

Press F1-help within the table maintenance on how to maintain patterns.

> **Note**
>
> If allowed patterns for callback URLs are not maintained then all requests are blocked.

## Activate Trace for Allowed/Disallowed Callback URL (Optional)

As an administrator, you can temporarily activate a trace for package `SWF_URL` in transaction `SWF_TRC`
to evaluate the allowlisting. When activated validated callback URLs are traced, you can use this feature to identify relevant
URLs.

1. Open transaction SWF\_TRC.
2. Choose **Create Trace for Package** from the toolbar.
3. Create a trace for package SWF\_URL.
4. Adopt the time the trace shall be active according to your preference by changing **Activate Trace From**
   and **Activate Trace Until**.
5. Choose **Save**.

   To activate the traces for component
   `BC-BMT-WFM` from the menu:

   1. Open **Trace** → **Activate trace component…**.
   2. Select the entries for component `BC-BMT-WFM`.
   3. Activate using **Push** button.

When activated, trace entries are written with Logical Time/Date ALLOWLISTING and Code Reference URL\_CHECK for each validated
callback-URL. With these entries, additional data like the concrete URL and the check result is traced and can be displayed by
clicking on the data field of an entry.
