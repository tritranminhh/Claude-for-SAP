# Prepare SAP Cloud Connector and SAP S/4HANA for the SAP Task Center Connection
Source: https://help.sap.com/docs/ABAP_PLATFORM_NEW/a602ff71a47c441bb3000504ec938fea/5c6cf3d9e754468fbd6b3f5073fe085f.html?locale=en-US&version=202510.001

## Prerequisites

Make sure you have an SAP S/4HANA system and an SAP front-end system configured to
the SAP S/4HANA system.

## Procedure

1. Install and configure the SAP Cloud Connector:
   1. Install the Cloud Connector, version 2.12.5 or higher. For more information, see [Installation](https://help.sap.com/docs/ABAP_PLATFORM_NEW/a602ff71a47c441bb3000504ec938fea/cca91383641e40ffbe03bdc78f00f681.html?locale=en-US&version=202510.001).
   2. Perform the initial configuration of the Cloud Connector and define location ID as described in [Initial Configuration](https://help.sap.com/docs/ABAP_PLATFORM_NEW/a602ff71a47c441bb3000504ec938fea/cca91383641e40ffbe03bdc78f00f681.html?locale=en-US&version=202510.001).
   3. Configure the Cloud Connector. For more information, see [Configuration](https://help.sap.com/docs/ABAP_PLATFORM_NEW/a602ff71a47c441bb3000504ec938fea/cca91383641e40ffbe03bdc78f00f681.html?locale=en-US&version=202510.001).
   4. Configure a CA certificate for principal propagation. For more
      information, see [Configure a CA Certificate for Principal
      Propagation](https://help.sap.com/docs/ABAP_PLATFORM_NEW/a602ff71a47c441bb3000504ec938fea/cca91383641e40ffbe03bdc78f00f681.html?locale=en-US&version=202510.001).
   5. Configure principal propagation as described in [Configure Principal Propagation to an ABAP System
      for HTTPS](https://help.sap.com/docs/ABAP_PLATFORM_NEW/a602ff71a47c441bb3000504ec938fea/cca91383641e40ffbe03bdc78f00f681.html?locale=en-US&version=202510.001). Skip the Map Short-Lived Certificates to
      Users step.
   6. Configure a subject pattern for principal propagation using a unique property such as either
      `${user\_uuid}`, `${mail}`, or
      `${email}`, following the instructions in [Configure a Subject Pattern for Principal Propagation](https://help.sap.com/docs/ABAP_PLATFORM_NEW/a602ff71a47c441bb3000504ec938fea/cca91383641e40ffbe03bdc78f00f681.html?locale=en-US&version=202510.001). Generate and download a sample
      certificate for the subject pattern.
   7. Configure access control in the Cloud Connector for your SAP S/4HANA back-end system. For more information, see [Configure Access Control (HTTP)](https://help.sap.com/docs/ABAP_PLATFORM_NEW/a602ff71a47c441bb3000504ec938fea/cca91383641e40ffbe03bdc78f00f681.html?locale=en-US&version=202510.001).
      1. In the **Principal Type** field, select **X.509 Certificate (Strict Usage)**.
      2. In the **Host In Request Header** field,
         select **Use Internal Host**.
      3. In the Limit the Accessible Services for HTTP(S) step, set `/sap/opu/odata4/sap/` as the **URL
         Path** and select the **Path And All Sub-Paths** access policy.

      Note, that you need the virtual host and the virtual port for the setup of the SAP S/4HANA destination.
2. Configure the SAP S/4HANA system:
   1. Log on to the SAP S/4HANA system.
   2. Open the Profile Editor (transaction RZ10).
   3. Choose the instance profile (could also be the DEFAULT profile), select
      **Extended maintenance** and choose
      **Change**.
   4. Set the value of the
      **login/certificate\_mapping\_rulebased** parameter
      to `1`.
   5. If you are connecting multiple systems, you need to add the
      `icm/trusted_reverse_proxy` parameter multiple
      times, using an incremented index at the end.

      > **Note**
      >
      > **Example**
      > `icm/trusted_reverse_proxy_0
      > SUBJECT=”CN=vmw6281.wdf.sap.corp, OU=PM, O=SAP, C=DE”,
      > ISSUER=”CN=priv.root.ca, OU=PM, O=SAP,
      > C=DE”`

      Pay attention to the proper usage
      of quotation marks in the value. Please use the system certificate
      from step 1.e.
   6. Execute transaction CERTRULE.
   7. Upload the sample certificate that you have generated in the Configure a Subject Pattern for Principal
      Propagation step and choose **Rule** to create a rule.
   8. Make sure that depending on the subject pattern, the **Certificate Entry** is
      **Subject** and that the correct **Login As** method (Global User ID or E-Mail)
      are used.
   9. Make sure that the users have emails configured in the SAP S/4HANA
      system (transaction SU01).
3. Set up the use of Global User IDs in the S/4HANA system.
   1. Import the interface enhancement for global user ID using [3003462](https://me.sap.com/notes/3003462).
   2. Apply [3047993](https://me.sap.com/notes/3047993)  to use the user UUID in S/4HANA.
