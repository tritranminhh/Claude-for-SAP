# Artifacts for Integrating the Workflow Capability
Source: https://help.sap.com/docs/ABAP_PLATFORM_NEW/a602ff71a47c441bb3000504ec938fea/916eac85baf8416cada2fec9bfeb43fd.html?locale=en-US&version=202510.001

Overview of all artifacts that are necessary to integrate the workflow capability within the SAP Workflow Management into `SAP Business Workflow`, including the flexible workflow scenario). These are the artifacts
delivered by SAP in package SWW:

| Type | Name | Description |
| --- | --- | --- |
| Class | cl\_swf\_run\_cpwf\_callback | Completion handler triggered by `workflow capability within the SAP Workflow Management service` |
| Class | cl\_swf\_run\_cpwf\_cnt\_json\_hdl | Mapping handler that maps the task container to the `workflow capability within the SAP Workflow Management service` start context and back from the `workflow capability within the SAP Workflow Management service` context to the task container. |
| Class | cl\_swf\_run\_cpwf\_handle | Starts the `workflow capability within the SAP Workflow Management service` and provides the terminating end event. |
| Class | cl\_swf\_run\_cpwf\_wi\_exit | Routs the cancellation of the `SAP Business Workflow` to the `workflow capability within the SAP Workflow Management service`. |
| Exception Class | cx\_swf\_run\_cpwf\_callback | Any exception happening in the class cl\_swf\_run\_cpwf\_callback |
| Exception Class | cx\_swf\_run\_cpwf\_handle | Any exception happening in the class cl\_swf\_run\_cpwf\_handle |
| Exception Class | SWF\_ADMIN 100 | Exception text used in the integration of `workflow capability within the SAP Workflow Management service` in `SAP Business Workflow` |
| Exception Class | SWF\_ADMIN 101 | Exception text used in the integration of `workflow capability within the SAP Workflow Management service` in `SAP Business Workflow` |
| Function Group | sww\_run\_cpwf | Function group for all function modules for the integration of the `SAP Business Workflow` and the `workflow capability within the SAP Workflow Management service` |
| Function Module | sww\_run\_cpwf\_json\_to\_cnt | Maps back the values of the `workflow capability within the SAP Workflow Management service` context to the task container and is present in the mapping of the terminating end event. |
| Standard Task | 77408500 | Used as a copy template that must be copied. In addition, the task container must be adjusted. |
