# Maintain Business Roles and Business Users
Source: https://help.sap.com/docs/ABAP_PLATFORM_NEW/a602ff71a47c441bb3000504ec938fea/9bd2c0b797314c82918e1a3c67656607.html?locale=en-US&version=202510.001

As a preparation to monitor messages for the integration of the `workflow capability within the SAP Workflow Management service`, you assign business roles to a business user.

## Procedure

1. Log on to the SAP Fiori launchpad as an administrator user.
2. With the **Maintain Business Roles** app, create and edit business roles and add business catalogs to the roles.
   1. To grant access to the **Assign Recipients to Users** app, add the business catalog
      **Communication Management – Message Monitoring Configuration** (SAP\_CA\_BC\_COM\_CONF\_PC) to a
      business role.
   2. To grant access to the **Message Dashboard** app, add the business catalog **Business Network
      Integration** (SAP\_BR\_CONF\_EXPERT\_BUS\_NET\_INT) to a business role.

   Both business catalogs are also contained in the business role template **Configuration Expert – Business Network
   Integration** (SAP\_BR\_CONF\_EXPERT\_BUS\_NET\_INT).
3. With the **Maintain Business User** app, provide business users access to the business roles.
