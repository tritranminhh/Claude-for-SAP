# Configuration Settings for Document Management (DMS)
Source: https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/1317b7d3a93c4763a041b49532666fd7/6ec4f07818b64868bdee115ca83f7109.html?locale=en-US&version=2025.001

This topic describes the steps you should perform in SAP `S/4HANA` to connect to the SAP
Document Management Service, Application Option. As a prerequisite, you should have
already installed a content server.

## Connecting the CMIS Repository to the Associated ABAP Connector Class

Connect the CMIS repository to the associated ABAP connector class.

1. Execute transaction `SM30`.
2. Enter `CMISD\_SERVICE` in the **Table/View** field.
3. Choose **Maintain**.
4. Choose **New Entries**.
5. Specify the following details:

   | Field | User Action |
   | --- | --- |
   | Repository ID | Enter a name for the repository. |
   | Class/Interface | `CL\_CV\_DC\_SERVER\_FACTORY` |
6. Save your changes.

## Defining Document Types

This section describes the steps required to define the document types in DMS.

> **Note**
>
> Document types categorize documents according to their distinguishing
> features and the organizational processes that result from them.

> **Note**
>
> You can skip this step if the required document types are already present in
> the system.

1. To define the document types, navigate to the following path in the
   Customizing: **SAP Customizing Implementation Guide** → **Cross-Application Components** → **Document Management** → **Control Data** → **Define DMS Document Types**.
2. Choose **New Entries**.
3. Specify the following details:

   | Field | User Action | Note |
   | --- | --- | --- |
   | Document Type | Enter the document type. |  |
   | Document Type Description | Enter the description. |  |
   | Use KPro | Select the checkbox. | Indicates that the uploaded documents would be checked in to the defined storage systems (content repositories) using `SAP Knowledge Provider (KPro)`. |
   | Version Assgmt | Select the checkbox. |  |
   | Change Docs | Select the checkbox. |  |
   | Display Object Links | Select the checkbox. |  |
   | Internal Number Range | Enter the internal number range. |  |
   | External Number Range | Enter the external number range. |  |
   | Number Exit | Enter `MCDOKZNR`. | Choose **Default** to generate this value. |
   | Vers. No. Incr. | Enter `1`. | Choose 1 if you want versions to start with a numbering of "00" instead of "01". |
4. Save your changes.
5. Navigate to the previous screen.
6. Repeat steps 3 and 4 for the document type that is to represent a folder
   in DMS.

## Defining Document Type as Folder

This section describes the steps required to define the document types for creating document folders.

> **Note**
>
> You can skip this step if the required folder types are already present in the system.

1. To customize the document type as a folder, navigate to the following path in the Customizing: **SAP Customizing Implementation Guide** → **Logistics General** → **Product Lifecycle Management** → **PLM Web User Interface** → **Objects in PLM Web UI** → **Document in PLM Web UI** → **Define Document Types for Folder Creation**.
2. Choose **New Entries**.
3. Enter the document type created in step 6 of the **Defining Document
   Types** section.
4. Save your changes.

## Setting Up the Content Repository and Storage Category

**Prerequisite**: Ensure that a content server is installed.

This section describes the steps required to set up your storage system (content repository). These settings determine the storage system in
which the documents of a specific document type are stored in the `SAP Knowledge Provider (KPro)`. You can store
documents in KPro by selecting the **Use KPro** check box while creating the document type in the **Define
DMS Document Types** customizing activity (as described in the section **Defining Document Types**).

This section also describes the steps required to set up logical views (storage categories) for a storage system (content repository).
Setting up the storage categories allow you to store the documents in a more structured way by using several views.

1. Define a storage system (content repository) to store your documents.

   1. To define a storage system, navigate to the following path in the Customizing: **SAP Customizing Implementation Guide** → **Cross-Application Components** → **Document Management** → **General Data** → **Settings for Storage Systems** → **Maintain Storage System**.
   2. Choose **Display/change**.
   3. Choose **Create** and specify the following details:

      | Field | User Action |
      | --- | --- |
      | Content Rep | Enter a name for the content repository. |
      | Description | Enter a description for the content repository. |
      | Document Area | Select `Document Management System`. |
      | Storage type | Select `HTTP content server`. |
      | Version no. | Select `0046`. |
      | HTTP server | Enter the content server IP address. |
      | Port Number | Enter the content server port number. |
      | HTTP Script | Enter `ContentServer/ContentServer.dll` |
   4. Choose **Test connection**.
   5. Choose **CS Admin** to create a new content repository and then choose
      **Display/Change**.
   6. Save your changes.
2. Define a storage category for the content repository.

   1. To define a storage category, navigate to the following path in Customizing: **SAP Customizing Implementation Guide** → **Cross-Application Components** → **Document Management** → **General Data** → **Settings for Storage Systems** → **Maintain Storage Category**.
   2. Choose **New Entries** to create a new storage category.
   3. Specify the following details:

      | Field | User Action |
      | --- | --- |
      | Category | Enter the storage category. |
      | Description | Enter a description. |
      | Document Area | Select DMS. |
      | Content Rep. | Enter the content repository name entered in Step 1c. |
   4. Save your changes.

## Defining Profile Settings for DMS in SAP Document Management Service, Application Option

This section describes the steps required to define the profile settings for DMS in the
repository connected to the SAP Document Management Service, Application Option.

1. Define a profile for DMS in the repository.

   1. To define the profile, navigate to the following path in Customizing: **SAP Customizing Implementation Guide** → **Cross-Application Components** → **Document Management** → **Integration with SAP Document Center** → **Profile Settings for SAP Document Center**.
   2. Choose **New Entries** to create a new profile.
   3. Specify the following details:

      | Field | User Action |
      | --- | --- |
      | SAP Document Center Profile | Enter a profile name. |
      | Document Center Profile Description | Enter a description. |
      | Default | Select the checkbox. |
      | Usage | Select the usage if required. |
   4. Save your changes.
2. Maintain default settings for document type, folder type, storage category, public folder, private folder, and
   classification.

   1. Select the profile that you just created and navigate to the **Default Setting** configuration
      step.
   2. Specify the following details:

      | Field | User Action |
      | --- | --- |
      | Document Type | Enter the document type created in step 3 of the **Defining Document Types** section. |
      | Document Type (document type that is used to represent a folder) | Enter the document type created in step 6 of the **Defining Document Types** section. |
      | Storage Category | Enter the storage category created in step 2 of the **Setting Up the Content Repository and Storage Category** section. |
      | Show Public Folder | Select the checkbox. |
      | Show Private Folder | Select the checkbox. |
      | Show Classification | Select the checkbox. |
   3. Save your changes.
