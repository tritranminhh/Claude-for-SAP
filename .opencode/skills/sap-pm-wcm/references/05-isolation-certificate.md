# Isolation Certificate
Source: SAP S/4HANA 2025 FPS01 – PM-WCM

An isolation certificate represents the WCM object that defines and manages the isolation measures required to secure equipment or assets before maintenance work begins\. It ensures that all isolation activities, such as cutting oﬀ energy sources, applying tags, locking devices, and verifying isolation, are carried out correctly to create a safe working environment\. The isolation certificate protects technicians by ensuring that the equipment is fully separated from hazardous energy during the work permit activities\.

The safety certificate is a re\-usable object\. It contains the following information:

- General Information: The General Information tab provides information about the following key attributes:

 Isolation Certificate Number: A unique number that helps to identify the isolation certificates\. The isolation certificate number enables easy storage and retrieval of isolation certificate information\.

 General Data: The description provides the title to the isolation certificate and the long text gives more information about the certificate\. The validity shows the start date and time and the duration of the certificate\.The reference work permit, reference isolation certificate, and the reference isolation certificate template show the reference objects used during the creation of the isolation certificate and provide the link to the respective objects\.

 Reference Object: The reference object specifies the main technical object \(functional location or equipment\) that needs to comply with the safety standards\.

 Responsibility: Represents the department or groups responsible for the execution of the tasks\. The main work center is in charge when a maintenance task is performed\. The authorization group provides authorization required to process the WCM objects\. The planner group represents the group of employees who are responsible for planning and processing the maintenance activities\.

  Location Data: Provides the location details of the maintenance plant\.

 Administrative Information: Provides the user related information recorded by the system, such as created by, created on, changed by, and changed on\.

- Items: Specifies the list of objects that require isolation as part of the lockout/tagout process\. These can include technical objects such as equipment and functional locations maintained in the system, as well as other objects that are not recorded in master data\.
- Object List: Specifies the list of technical objects required to be part of the maintenance activity\.
- Assigned Permits: Specifies the work permits that are associated with the isolation certificate\. When a work permit is assigned to an isolation certificate, the control measures in the certificate become an integral safety requirement for managing the safety in the assigned work permit\.
- Approvals: Defines the permissions required from the concerned authorities for the execution\.
- Partners: Specifies the people who are involved in the execution of the task \(for example, person responsible or external vendors\)\.
- Status: Displays the status sequence the isolation certificate has undergone\.
- Output Items: Displays the system\-generated outputs related to the isolation certificate\. These outputs may include documents such as PDFs or email notifications that are created\.
- Attachments: Includes the documents, images, and URLs that can provide additional information about the required work\.
