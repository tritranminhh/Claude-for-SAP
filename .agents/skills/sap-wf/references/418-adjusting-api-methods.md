# Adjusting API Methods
Source: https://help.sap.com/docs/ABAP_PLATFORM_NEW/a602ff71a47c441bb3000504ec938fea/692bcd6739ec4eefbca846a55c0affc5.html?locale=en-US&version=202510.001

Check whether the object type contains methods that invoke BAPIs.

Ensure that any APIs that are used in the implementation can cope with the extended
field length of the key field.

If this is the case, continue as follows:

1. Adapt the function module invocation such that the correct BAPI parameters are supplied.
2. If the method is flagged as an API method, add the required key parameters.

If the key is defined by a GUID, ensure that the logical key
(`object-private-key`) is used.
