# Frontend Configuration for Visual Enablement
Source: https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/1317b7d3a93c4763a041b49532666fd7/94a548fd780b41b68fc135432599fcfe.html?locale=en-US&version=2025.001

If you want to use the Visualization SaaS application for `SAP Integrated Product
Development` (BTP cloud solution)
for the 3D visualization of document info record data, you need to carry out the
configuration steps described here.

You need to specify the corresponding destination for the API endpoints to enable communication
between the systems and grant technical / service user authentication for the cloud
solution.

> **Note**
>
> These configurations are necessary only if you have chosen the following options in the
> backend Customizing activity **Define Visual Enablement**: **with SAP IPD
> Visualization** for **Generate Visuals**, and **SAP IPD Visualization
> Model** for **Retrieve Visuals**. For more information, see [Backend Configuration and Logging for Visual Enablement](https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/1317b7d3a93c4763a041b49532666fd7/e45771f2b6ad41f2b52d9df3fbb25fd8.html?locale=en-US&version=2025.001 "The system supports various visualization options and conversion engines for the 3D visualization of business data.").

> **Note**
>
> The user email address is passed on to the Visualization SaaS
> application for `SAP Integrated Product
> Development` for metering
> purposes. For more information, see [Security and Data Protection and Privacy](https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/1317b7d3a93c4763a041b49532666fd7/3b74cfdbcb284f95a04439c36a66b23a.html?locale=en-US&version=2025.001) in the `SAP Integrated Product
> Development` security
> guide.

## Setting Up RFC Destinations for Visual Enablement

Create the RFC destinations that are needed to enable the RFC communication between SAP
S/4HANA and the BTP Cloud Visualization SaaS application for `SAP Integrated Product
Development`.

For details on how to configure RFC connections securely, see the chapter
**Network and Communication Security** of the Security Guide
for [SAP S/4HANA 2023](https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE?task=implement_task).

**Prerequisites**

- You are familiar with the necessary steps for  [Establishing a connection using a
  destination](https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/1317b7d3a93c4763a041b49532666fd7/753088fc00704d0a80e7fbd6803c8adb.html?locale=en-US&version=2025.001).
- You have the authorizations for the following transactions:
  - `SM59` for creating an RFC
    destination
  - `OA2C\_CONFIG` for configuring the OAuth 2.0 client
- You have the authorizations to define and use an OAuth 2.0 configuration (see
  the prerequisites stated in [Prerequisites for Configuration of an OAuth 2.0 Client
  for Accessing a Service Provider](https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/1317b7d3a93c4763a041b49532666fd7/e815bb97839a4d83be6c4fca48ee5777.html?locale=en-US&version=2025.001)):
  - `S\_OA2C\_ADM` for the definition
  - `S\_OA2C\_USE` for the usage
- The server certificate CA chain of API host and UAA host need to exist in STRUST
  as SSL client certificates.
- The API host needs to be whitelisted in the `TA
  UCONCOCKPIT` as trusted network zone by adding it there
  to the HTTP allow list: scheme = https, host rule = "<api host FQDN; e.g.
  api.ingress.eu20.ve.shoot.live.k8s-hana.ondemand.com>", port rule = 443, path
  rule = /app/\*
- If you want to use the SaaS applications of `SAP Integrated Product
  Development`, you
  need to set up the PLMSI technical component. For detailed information, see
  [About Integrating SAP Integrated Product Development
  with SAP S/4HANA, SAP S/4HANA Cloud Private Edition, or SAP
  ERP](https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/1317b7d3a93c4763a041b49532666fd7/4df04d4f4a3e4165ab927a961890fa79.html?locale=en-US&version=2025.001).

### Subscribe to the SaaS application for Visualization

You need to subscribe to the BTP Cloud Visualization SaaS application for `SAP Integrated Product
Development` to be able
to use this visualization service. Follow the documentation on [Subscribing to the SaaS Applications](https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/1317b7d3a93c4763a041b49532666fd7/47f083fdefc44148a1504c22e5fea225.html?locale=en-US&version=2025.001).

### Get your Credentials

Before setting up the destinations, you need to find the credentials that are
required to configure the HTTP destination as follows:

1. In the SAP BTP cockpit, choose **Services** >
   **Instances**.
2. In the **Instances** view, locate the row with the
   instance `Visualization`.
3. Choose the link in the **Credentials** column (or
   choose **Create Service Key** in the context menu, if
   no credential exists yet).

   A dialog box appears with the credentials in JSON format.

This JSON file holds the necessary attributes to configure the UAA and API
endpoints:

- UAA hostname: In section "uaa" under "url": https://<`your
  UAA hostname`>"
- API hostname: Retrieve the value from the "api" field in the "endpoints" object of the
  Visualization credentials. Use this hostame for the API destination
  only. The full API url should be constructed as
  https://<`api hostname`>/app".
- Username: In section "uaa" under "clientid": “<`customer
  specific username`>"
- Password: In section "uaa" under "clientsecret": "<`customer
  specific password`>"

  (You need the username and password both for the UAA destination and for
  configuring the OAuth configuration as part of the API destination.)
- Prefix for scopes (needed for the Oauth Profile): In section “uaa” under
  “clientid” the code snippet after the pipe symbol:
  “….3a3b12345c6789!a123 | < CUSTOMER SPECIFIC PREFIX>

Create the RFC destination as follows:

### Configuring the UAA Endpoint (User Account and Authentication)

The definition of the destination contains the UAA endpoint to get the access token for
communication with the cloud solution on BTP. As shown below, the access token
endpoint is defined by the target settings. The login-credentials as basic
authentication are the **clientid** as the user attribute and
**clientsecret** as the password attribute.

1. In transaction `SE59`, choose **Create**.
2. Under **Destination**, enter a RFC destination name and select
   **Connection Type**: **G HTTP connection to
   external server**.
3. Choose **Continue**.
4. Under **Description**, enter some explanatory text, for example
   `Consumer account UAA`.
5. Under **Technical Settings**, fill in these fields:

   - **Host**: The UAA hostname from the JSON file (see before under
     **Get your Credentials**)
   - **Path Prefix**: /oauth/token
   - **Port**: 443 (only if using other than standard port)
6. Under **Logon & Security**:

   - Activate **Basic authentication**
   - **User**: The clientid from the JSON file (see before under
     **Get your Credentials**).
   - **Password**: The clientsecret from the JSON file.

### Configuring the API Endpoint

The definition of the destination contains the API endpoint of the visualization services of
`SAP Integrated Product
Development` in
the cloud. The API endpoint includes capabilities to create and retrieve 3D
visualization models and to run several several services, such as file upload.

The following steps show an example of how to configure the API endpoint. The
authentication to access the API services is documented under
**Authentication Settings** in this chapter.

1. In transaction `SE59`, choose **Create**.
2. Under **Destination**, enter a RFC destination name and select
   **Connection Type**: **G HTTP connection to
   external server**.
3. Choose **Continue**.
4. Under **Description**, enter some explanatory text, for example
   `HTTP Destination to External Server`.
5. Under **Technical Settings**, fill in these fields:

   - **Host**: The API hostname from the JSON file
     (see before)
   - **Path Prefix**: /app
   - **Port**: 443 (only if using other than standard port)
6. Under **Logon & Security**:

   Leave enabled the default setting **Do not use a user**.

### Authentication Settings

Before you set the authentication settings, you need to create an OAuth Profile as a client
profile and the corresponding OAuth configuration. OAuth settings consist of an
OAuth profile and the corresponding configuration. The profile is specified by a
type and it contains all OAuth configurations for a project.

**Create an OAuth Profile**

1. To create a client profile, go to transaction `/SE80`.
   Choose **Create** → **Others** → **OAuth 2.0 Profile**. Select the profile type
   **HANA\_CLOUD\_PLATFORM**. Select the required
   package or create a dedicated package. On the
   **Administration** tab, verify that the
   attribute **No Authorization check** is
   selected.

**Create an OAuth Configuration**

1. You can maintain an OAuth configuration using transaction `/OA2C\_CONFIG`.
   This transaction starts the browser session for the maintenance of an
   OAuth configuration.
2. Specify the following attributes for the following:
   - **General Settings**

     - OAuth 2.0 Client ID (under the
       **Administration** tab under
       **General Settings**), (use the
       client ID from the JSON file shown in section
       **Get your Credentials**
       before)
     - Client Secret (from the JSON file)
   - **Authorization Server Settings**

     - Authorization Endpoint
     - Token Endpoint with reference to "<your UAA
       hostname>" and /oauth/token path

   Set the following values for the attributes within the configuration for
   **Access Settings**:

   - Client Authentication: Basic
   - Resource Access Authentication: Header Field
   - Selected Grant Type: Client Credentials
3. Make sure that only minimal authorization is given for the BTP service by enabling the
   following scopes. Scopes are pieces of information that carry an
   arbitrary value representing the permissions associated with a user. We
   recommend that you only enable the following scopes (use the prefix as
   created by the JSON file under **Get your Gredentials**
   - see above).

   Recommended Scopes

   | Scope | Example |
   | --- | --- |
   | read-content | <customer-specific>.read-content |
   | import-content | <customer-specific>.import-content |
   | convert | <customer-specific>.convert |
   | author-content | <customer-specific>.author-content |

   The Roles & Scopes landscape is created and associated with the BTP XSUAA service
   during the infrastructure process, which is responsible for managing
   user authentication and authorization. For more information, see [Define OAuth Scopes](https://help.sap.com/docs/btp/sap-btp-neo-env-internal/define-oauth-scopes) and [Example: Grant Scopes as Authorities by a Receiving
   Application](https://help.sap.com/docs/btp/restructuring-dev-section/example-grant-scopes-as-authorities-by-receiving-application). For information on the general business
   configuration and access control for the SaaS applications of `SAP Integrated Product
   Development`,
   see [Business Configuration for Visualization](https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/1317b7d3a93c4763a041b49532666fd7/1bfdb8b2f0264b66a818a2a889ee8c31.html?locale=en-US&version=2025.001).
   For information on the configuration needed for using the public API for
   Visualization, see [Configuration for Using APIs](https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/1317b7d3a93c4763a041b49532666fd7/1bfdb8b2f0264b66a818a2a889ee8c31.html?locale=en-US&version=2025.001).

**Set the Authentication Settings**

OAuth settings consist of an OAuth profile and the corresponding configuration. The profile
is specified by a type and is referenced by all configurations for a project.
The authentication settings for the API endpoint must be provided through the
OAuth configuration. The settings must be associated with the API endpoint
within the destination, as shown in the following. The OAuth-configuration
itself includes the parameters for authentication that correspond to the
subscribed instance.

1. On the **Logon & Security** tab, leave the default
   settings (**Do not use a user**, **Do not
   send logon ticket**)
2. Choose **OAuth Settings**.

   - **Profile**: Enter the profile that you have
     created before.
   - **Configuration**: Enter the configuration
     that you have created before.

## Enabling Cross-Domain Requests for URL Retrieval for Visuals

You need to enable Cross-Origin Resource Sharing (CORS) on your SAP NetWeaver system
to enable cross-domain requests for retrieving data from backend systems. CORS is a
standard mechanism on the web that enables cross-domain requests from web
applications to reach servers on different domains. Cross-origin requests could also
be thought of as “cross-domain requests”. Browsers block cross-origin requests
whenever the required HTTP headers are not available in the response (see also [Cross-Origin Resource Sharing (CORS)](https://sap.github.io/spartacus-docs/cors/)).

Identify your system server scenario and follow the steps as outlined for your
setup:

### Embedded Content Server on ABAP system

> **Note**
>
> If CORS is deactivated in the system by default, go to transaction
> `RZ11` and set the system parameter
> `icf/cors\_enabled` to `1` (the
> default is `0`) to activate CORS.

If you have an embedded content server on an ABAP system, you need to add your
content server to the HTTP allowlist:

1. Enter transaction code: `UCONCOCKPIT`.
2. Change **Scenario** to **HTTP Allowlist Scenario**.
3. Select the context type **Cross-origin Resource Sharing** (select **Context Type** → **Execute Selection** or double-click the context type).
4. In the **Logged HTTP Allowlist Checks** screen area, choose **To Allowlist** for a
   selected log entry to add a corresponding URL pattern to the allowlist.

   A
   dialog box appears showing the data of the selected service path and the
   associated original host name.
5. Enter the details of your content server host. Ensure **Allow
   Credentials** is selected and that all required options are
   allowed.
6. Select **Next** and then **Save**.

   > **Note**
   >
   > **Tip**
   > Depending on your security policy, you may need to maintain the same
   > settings for your frontend server.

   > **Note**
   >
   > You can specify a range of host names
   > using “\*” and you can specify multiple host names separated by commas.
   > If you specify a higher-level service path, the configuration also
   > applies to all lower-level service paths.

### SAP Standalone Content Server

If you use an SAP standalone content server, you can use an **ICM
script** to set up cross-origin resource sharing (CORS) between
your systems:

Add a CORS rewrite rule to support cross-domain requests from your frontend
server (Fiori Launchpad) to the standalone content server, as described in step
3 of [Live Data Connection to SAP BW Using a Direct CORS
Connection via ICM Script | SAP Help Portal](https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/1317b7d3a93c4763a041b49532666fd7/00f68c2e08b941f081002fd3691d86a7.html?locale=en-US&version=2025.001). Add the following
content to the rewrite file and enable CORS for the content server (adapt the
following two lines):

`if %{HEADER:ORIGIN}
regimatch ^(https:\/\/)?<HOSTNAME>`

`if %{PATH} regimatch
(\/sap\/bc\/contentserver\/\*)`

### SAP Document Management service on BTP

If you are using the SAP Document Management service on BTP instead of a content server, you
do not need a CORS configuration in the BTP service, as you are using the SAP
Document Management service on BTP as an SAP S/4HANA content server.

For a general overview, follow the steps in [Document Management Service, Repository Option](https://help.sap.com/docs/document-management-service/sap-document-management-service-development/document-management-service-repository-option).

For more information on destinations, refer to the  [Create a Destination in the SAP BTP Cockpit](https://developers.sap.com/tutorials/cp-cf-create-destination.html)
tutorial in the [SAP Developer Center](https://developers.sap.com/) (no official product
documentation).

### Security Administration

You need to configure allowed origins in your Security Administration for the Visualization
SaaS application for `SAP Integrated Product
Development`. Maintain
the SAP S/4HANA frontend server as host for the allowed origins. If this setting
is missing, the visualization application does not accept the cross-system call
to load visualizations from BTP. Refer to the primary help to learn about the
required structure for the origin. For detailed information, see [Configuring Allowed Origins](https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/1317b7d3a93c4763a041b49532666fd7/ed6e61ceaed5455f8b2611d2c5eba943.html?locale=en-US&version=2025.001).

### Related Information

[Cross-Origin Resource Sharing (CORS)](https://sap.github.io/spartacus-docs/cors/)

[Information on Origins](https://developer.mozilla.org/en-US/docs/Web/HTTP/Headers/Origin)(no official SAP
documentation)

## Enabling Caching for Visuals Retrieval

You can enable caching for the retrieval of visuals from the BTP Document Server. We recommend
that you use caching to optimize the application performance for larger file numbers
or bigger monolithic 3D models.

### SAP Document Management service on BTP

If you are using the SAP Document Management service on BTP instead of a content server, you
can enable caching. To do so, ensure that the setting
**isClientCacheEnabled** is activated in the internal
repository. For more information, see [Internal Repository](https://help.sap.com/docs/document-management-service/sap-document-management-service/internal-repository).
